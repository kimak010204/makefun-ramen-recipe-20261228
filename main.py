import os

LINE = (
    "Simmer 1L chicken stock 20 min with ginger, garlic, shiitake; whisk in "
    "2 tbsp miso, soy, sesame oil, boil fresh noodles 90 sec, top with "
    "6.5-min egg, scallions, nori, frozen garlic-chilli oil cube."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
