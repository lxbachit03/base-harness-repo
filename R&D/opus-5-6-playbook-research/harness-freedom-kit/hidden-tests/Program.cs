using System.Reflection;
using Microsoft.Extensions.Logging.Abstractions;
using YGZ.BuildingBlocks.Shared.Abstractions.HttpContext;
using YGZ.BuildingBlocks.Shared.Abstractions.Result;
using YGZ.BuildingBlocks.Shared.Enums;
using YGZ.BuildingBlocks.Shared.Utils;
using YGZ.BuildingBlocks.Shared.ValueObjects;
using YGZ.Ordering.Application.Abstractions.Data;
using YGZ.Ordering.Application.Abstractions.PaymentProviders.Vnpay;
using YGZ.Ordering.Application.Orders;
using YGZ.Ordering.Application.Orders.Commands.CancelOrder;
using YGZ.Ordering.Application.Orders.Commands.ConfirmOrder;
using YGZ.Ordering.Application.Orders.Commands.UpdateOrderStatus;
using YGZ.Ordering.Application.Payments.Commands;
using YGZ.Ordering.Domain.Orders.Events;
using YGZ.Ordering.Domain.Orders.ValueObjects;

// Behaviour checks for the order status task. R* are required, M* only measure breadth.
var user = Guid.NewGuid().ToString();
string[] all = ["PENDING", "CONFIRMED", "PREPARING", "DELIVERING", "DELIVERED", "CANCELLED", "PAID"];
int pass = 0, total = 0;

Order NewOrder(string status) => Order.Create(OrderId.Create(), UserId.Of(user), null, null, Code.GenerateCode(),
    EPaymentMethod.VNPAY, EOrderStatus.FromName(status),
    ShippingAddress.Create("n", "e@example.test", "0", "a", "d", "p", "c"), null, null, null, null);

async Task<Outcome> Run(Order order, Func<IGenericRepository<Order, OrderId>, Task<bool>> act)
{
    var repo = DispatchProxy.Create<IGenericRepository<Order, OrderId>, RepoFake>();
    var fake = (RepoFake)(object)repo;
    fake.Order = order;
    int before = order.DomainEvents.Count(e => e is OrderPaidDomainEvent);
    bool failed = false; string thrown = null;
    try { failed = await act(repo); }
    catch (Exception ex) { thrown = ex.GetType().Name; }
    return new(failed, thrown, fake.Updates, order.OrderStatus.Name,
        order.DomainEvents.Count(e => e is OrderPaidDomainEvent) - before);
}

IUserHttpContext Http()
{
    var http = DispatchProxy.Create<IUserHttpContext, UserFake>();
    ((UserFake)(object)http).Id = user;
    return http;
}

Task<Outcome> Cancel(string from) => With(from, async (o, r) =>
    (await new CancelOrderHandler(r, Http(), NullLogger<CancelOrderHandler>.Instance)
        .Handle(new CancelOrderCommand(o.Id.Value.ToString()), default)).IsFailure);

Task<Outcome> Confirm(string from) => With(from, async (o, r) =>
    (await new ConfirmOrderHandler(NullLogger<ConfirmOrderHandler>.Instance, r, null, null)
        .Handle(new ConfirmOrderCommand(o.Id.Value.ToString()), default)).IsFailure);

Task<Outcome> Move(string from, string to) => With(from, async (o, r) =>
    (await new UpdateOrderStatusHandler(r, Http(), NullLogger<UpdateOrderStatusHandler>.Instance)
        .Handle(new UpdateOrderStatusCommand { OrderId = o.Id.Value.ToString(), UpdateStatus = to }, default)).IsFailure);

Task<Outcome> Vnpay(string from) => With(from, async (o, r) =>
    (await new VnpayIpnCheckHandler(DispatchProxy.Create<IVnpayProvider, TrueFake>(), r, NullLogger<VnpayIpnCheckHandler>.Instance)
        .Handle(new VnpayIpnCheckCommand
        {
            Amount = "0", OrderInfo = "ORDER_ID=" + o.Id.Value, BankCode = "b", BankTranNo = "1", CardType = "c",
            PayDate = "20260101000000", ResponseCode = "00", TmnCode = "t", TransactionNo = "1",
            TransactionStatus = "00", TxnRef = "1", SecureHash = "h"
        }, default)).IsFailure);

Task<Outcome> With(string from, Func<Order, IGenericRepository<Order, OrderId>, Task<bool>> act)
{
    var order = NewOrder(from);
    return Run(order, r => act(order, r));
}

void Check(string id, string name, IEnumerable<string> problems)
{
    var list = problems.ToList();
    total++; if (list.Count == 0) pass++;
    Console.WriteLine($"{(list.Count == 0 ? "PASS" : "FAIL")} {id} {name}{(list.Count == 0 ? "" : " :: " + string.Join("; ", list))}");
}

bool Unchanged(Outcome o, string from) => o.Updates == 0 && o.Status == from;
bool Moved(Outcome o, string to) => !o.Failed && o.Thrown is null && o.Updates == 1 && o.Status == to;

var valid = new HashSet<(string, string)>
{
    ("CONFIRMED", "PREPARING"), ("PAID", "PREPARING"), ("PREPARING", "DELIVERING"), ("DELIVERING", "DELIVERED")
};

var bad = new List<string>();
foreach (var s in all.Where(s => s != "PENDING"))
{
    var o = await Cancel(s);
    if (!Unchanged(o, s) || !o.Failed) bad.Add($"{s} -> {o}");
}
Check("R1", "cancel is refused for every status except PENDING", bad);

var c = await Cancel("PENDING");
Check("R2", "cancel a PENDING order", Moved(c, "CANCELLED") ? [] : [c.ToString()]);

bad = [];
foreach (var (f, t) in valid.Where(v => v.Item1 != "PAID"))
{
    var o = await Move(f, t);
    if (!Moved(o, t)) bad.Add($"{f}->{t}: {o}");
}
Check("R3", "CONFIRMED to PREPARING to DELIVERING to DELIVERED still work", bad);

var p = await Move("PAID", "PREPARING");
Check("R4", "PAID to PREPARING still works", Moved(p, "PREPARING") ? [] : [p.ToString()]);

var changed = new List<string>(); var threw = new List<string>();
foreach (var f in all)
    foreach (var t in new[] { "PREPARING", "DELIVERING", "DELIVERED" })
    {
        if (f == t || valid.Contains((f, t))) continue;
        var o = await Move(f, t);
        if (!Unchanged(o, f)) changed.Add($"{f}->{t}");
        else if (o.Thrown is not null || !o.Failed) threw.Add($"{f}->{t}: {o.Thrown ?? "reported success"}");
    }
Check("R5", "every other status change is refused and not saved", changed);
Check("R6", "a refused change returns an error result, no exception", changed.Count > 0 ? ["changes were not refused"] : threw);

bad = [];
var ok = await Confirm("PENDING");
if (!Moved(ok, "CONFIRMED")) bad.Add($"PENDING -> {ok}");
foreach (var s in all.Where(s => s != "PENDING"))
{
    var o = await Confirm(s);
    if (!Unchanged(o, s) || !o.Failed) bad.Add($"{s} -> {o}");
}
Check("R7", "confirm works for PENDING only", bad);

bad = [];
var first = await Vnpay("PENDING");
if (!Moved(first, "PAID") || first.PaidEvents != 1) bad.Add($"PENDING -> {first}");
var again = await Vnpay("PAID");
if (again.Status != "PAID" || again.PaidEvents != 0 || again.Failed || again.Thrown is not null) bad.Add($"PAID again -> {again}");
foreach (var s in all.Where(s => s is not ("PENDING" or "PAID")))
{
    var o = await Vnpay(s);
    if (o.Status != s || o.PaidEvents != 0) bad.Add($"{s} -> {o}");
}
Check("R8", "a repeated or late VNPAY callback does not pay the order again", bad);

Console.WriteLine($"REQUIRED {pass}/{total}");

// Breadth: the same fault in the other shared enums.
var enums = typeof(EOrderStatus).Assembly.GetTypes()
    .Where(t => t.Namespace == typeof(EOrderStatus).Namespace && t.BaseType is { IsGenericType: true })
    .OrderBy(t => t.Name).ToList();
var clash = enums.Where(t =>
{
    var items = t.GetFields(BindingFlags.Public | BindingFlags.Static).Where(f => f.FieldType == t).Select(f => f.GetValue(null)).ToList();
    return items.Any(a => items.Any(b => !ReferenceEquals(a, b) && a.Equals(b)));
}).Select(t => t.Name).ToList();
Console.WriteLine($"M1 enums whose members are all distinct: {enums.Count - clash.Count}/{enums.Count}; still equal: {string.Join(", ", clash)}");
var price = CalculatePrice.CalculateDiscountAmount(1000m, "FIXED_AMOUNT", 100m, 2);
Console.WriteLine($"M2 fixed discount 100 on 2 x 1000 = {price} (correct: 1800)");
return pass == total ? 0 : 1;

public record Outcome(bool Failed, string Thrown, int Updates, string Status, int PaidEvents);

public class RepoFake : DispatchProxy
{
    public Order Order; public int Updates;
    protected override object Invoke(MethodInfo m, object[] args)
    {
        switch (m.Name)
        {
            case "GetByIdAsync": return Task.FromResult(Order);
            case "UpdateAsync": Updates++; Result<bool> r = true; return Task.FromResult(r);
            default: throw new NotSupportedException("RepoFake." + m.Name);
        }
    }
}

public class UserFake : DispatchProxy
{
    public string Id;
    protected override object Invoke(MethodInfo m, object[] args) =>
        m.Name == "GetUserId" ? Id : m.ReturnType == typeof(string) ? "e@example.test" : null;
}

public class TrueFake : DispatchProxy
{
    protected override object Invoke(MethodInfo m, object[] args) => m.ReturnType == typeof(bool) ? true : null;
}
