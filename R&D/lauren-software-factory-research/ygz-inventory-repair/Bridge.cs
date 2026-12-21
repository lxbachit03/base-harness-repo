using System.Diagnostics;
using System.Text.Json;

// A second OS process uses the odd-numbered orders and the same fresh IDs.
// The rendezvous files contain only run-local coordination and result data.
static class Bridge
{
    public static bool Child { get; private set; }
    public static bool Parallel { get; private set; }
    public static int Case { get; private set; }
    static string directory = "";
    static Process? child;
    static string FileFor(string label, bool other = false) =>
        Path.Combine(directory, $"{Case}-{label}-{(Child ^ other ? 1 : 0)}");

    public static void Start(string[] args, string password)
    {
        Child = args.Length == 2;
        directory = Child ? args[1] : Directory.CreateDirectory("bridge-" + Guid.NewGuid().ToString("N")).FullName;
        if (Child) return;
        var info = new ProcessStartInfo("dotnet")
        {
            RedirectStandardInput = true, RedirectStandardOutput = true,
            UseShellExecute = false, CreateNoWindow = true
        };
        foreach (var item in new[] { "--roll-forward", "Major", "bin/Release/net8.0/Observer.dll", args[0], directory })
            info.ArgumentList.Add(item);
        child = Process.Start(info)!;
        child.StandardInput.WriteLine(password);
        child.StandardInput.Close();
    }

    public static bool Begin(string schedule)
    {
        Case++;
        Parallel = schedule != "serial";
        return !Child || Parallel;
    }

    public static bool Mine(int index) => !Parallel || (index % 2 == (Child ? 1 : 0));

    public static async Task Wait(string phase, bool soft = false)
    {
        if (!Parallel) return;
        File.WriteAllText(FileFor(phase), "");
        var clock = Stopwatch.StartNew();
        while (!File.Exists(FileFor(phase, true)))
        {
            if (soft && clock.ElapsedMilliseconds > 1200) return;
            if (clock.Elapsed.TotalSeconds > 25) throw new TimeoutException(phase);
            await Task.Delay(2);
        }
    }

    public static async Task Merge(List<object> results, JsonSerializerOptions json)
    {
        if (!Parallel) return;
        if (Child) File.WriteAllText(FileFor("data"), JsonSerializer.Serialize(results, json));
        await Wait("settled");
        if (Child) return;
        var other = JsonSerializer.Deserialize<JsonElement[]>(File.ReadAllText(FileFor("data", true)))!;
        for (int i = 0; i < other.Length; i++) results.Insert(i * 2 + 1, other[i]);
    }

    public static async Task Finish()
    {
        if (Child) return;
        await child!.WaitForExitAsync().WaitAsync(TimeSpan.FromSeconds(30));
        if (child.ExitCode != 0) throw new InvalidOperationException("second writer failed");
        child.Dispose();
    }
}

public class Gate(int participants, string label)
{
    private int pending = participants;
    private readonly TaskCompletionSource ready = new(TaskCreationOptions.RunContinuationsAsynchronously);
    private async Task Open()
    {
        try
        {
            await Bridge.Wait(label, label != "start");
            ready.TrySetResult();
        }
        catch (Exception e) { ready.TrySetException(e); }
    }

    public async Task Arrive()
    {
        if (Interlocked.Decrement(ref pending) == 0) _ = Open();
        if (label == "start") await ready.Task.WaitAsync(TimeSpan.FromSeconds(30));
        else if (await Task.WhenAny(ready.Task, Task.Delay(2400)) == ready.Task) await ready.Task;
    }
}
