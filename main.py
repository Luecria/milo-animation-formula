"""Write the deterministic competition formula using only the standard library."""

from pathlib import Path


FORMULA = "Lock sheet first: Milo=small round copper-orange tabby, dark ginger forehead M/tail rings, green eyes, short legs, teal collar; paste this exact description in every scene prompt. Chain: 1 rainy dusk street, Milo alone; 2 finds a paper rain lantern glowing in a puddle; 3 carries it by handle through rain; 4 light grows, rain softens; 5 lantern floats, lights whole street, Milo sits calmly beneath. Lock: 35mm eye-level medium-wide, slow dolly; amber vs blue-grey rain; lantern key always (offscreen in 1); 24fps,16:9,4s/scene,seed 42,approved sheet reference always. Sound each scene: rain -20dBFS unchanged; paw taps -26 while walking, silent sitting; hum -30 from 2; one continuous soft piano cue -28. Workflow: FLUX sheet then one still/scene, reference strength 0.9; Kling still-to-video, motion low, same template: character+scene+locks; Resolve assemble/grade, fixed 4500K. Check every scene against all locks; regenerate only failures. Keep fur/contact shadows."


def main() -> None:
    if not 1 <= len(FORMULA) <= 1000 or not FORMULA.strip():
        raise ValueError("Formula must contain 1-1000 characters and not be whitespace-only")
    if "\n" in FORMULA or "\r" in FORMULA:
        raise ValueError("Formula must be one paragraph with no trailing newline")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(FORMULA.encode("utf-8"))
    print(FORMULA)
    print(f"Character count: {len(FORMULA)}")


if __name__ == "__main__":
    main()
