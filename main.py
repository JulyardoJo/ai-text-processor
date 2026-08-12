from services.text_service import summarize_text


def main():
    print("=== AI Text Processor ===")

    text = input("Masukkan teks yang ingin diringkas: ").strip()

    if not text:
        print("Error: teks tidak boleh kosong.")
        return

    try:
        summary = summarize_text(text)

    except ValueError as exc:
        print(f"Error: {exc}")

    except RuntimeError as exc:
        print(f"Error: {exc}")

    else:
        print("\nSummary:")
        print(summary)


if __name__ == "__main__":
    main()