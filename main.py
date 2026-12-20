"""Wi-Fi dies: one funny sentence, the backup plan.

Candidate duel (judge: specific surprising idea > bored shrug, crisp
aloud, repeatable, shock alone earns little):
  A. Teach the houseplants Morse code and gossip with the fern, who
     has been dying to talk for years. Charming pun, but gentle.
  B. Tape a loading spinner to the TV and stare at it, buffering
     emotionally. Relatable, but the spinner gag is well-worn.
  C. Print my search history and read it aloud at dinner until the
     family fixes the router to make me stop. Strong stakes, yet the
     search-history trope is common and printing needs the network.
  D. Read the router manual aloud in a dramatic narrator voice until
     the Wi-Fi returns out of embarrassment. Clean, smaller laugh.
  E. Press a glass to the neighbor's wall and live-stream their
     dinner arguments in analog. Most specific and surprising image,
     a clear plan, and a punch phrase worth repeating. Winner: E.

Revision pass after first write: sharpen E -- drop "completely",
"drinking", "against" and the trailing "with no buffering at all",
folding the buffering joke into "buffering-free" so the sentence
lands crisply on the final word, "analog".
"""
import os

TEXT = (
    "When the Wi-Fi dies, I press a glass to my neighbor's wall and "
    "live-stream their dinner arguments in glorious, buffering-free analog."
)


def output_dir():
    """Where the grader expects entry.txt.

    MAKEFUN_OUTPUT_DIR wins when set (local runs, sandboxed checks);
    the bare /output mount is the fallback the harness provides.
    """
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def write_entry(text, directory):
    """Write text as entry.txt inside directory, world-readable.

    The umask is pinned before creating anything so the file mode
    does not depend on the caller's shell, and chmod afterwards
    covers the case where entry.txt already existed with a
    stricter mode from an earlier run.
    """
    os.umask(0o022)
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod(path, 0o644)
    return path


def main():
    write_entry(TEXT, output_dir())


if __name__ == "__main__":
    main()
