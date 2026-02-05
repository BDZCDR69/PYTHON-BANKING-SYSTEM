def loading_bar(delay):
    import time
    import sys
    bar = "■" * 20  # or however long your bar is
    print("\n" + "\t" * 2 + "🔄 Loading ", end="")
    for i in range(len(bar)):
        print(bar[i], end="")
        sys.stdout.flush()
        time.sleep(0.05)
    print("\n")
