import os
from market_data import get_market_snapshot, get_generation_time
from pdf_generator import generate_pdf
from whatsapp_sender import send_pdf_via_whatsapp


def main():
    candidate_name = "YE, Ying Yui Helen"

    output_dir = "output"
    os.makedirs(output_dir, exist_ok=True)

    output_path = os.path.join(output_dir, "market_snapshot.pdf")

    print("Fetching market data...")
    market_data = get_market_snapshot()

    generation_time = get_generation_time()

    print("Generating PDF...")
    generate_pdf(
        market_data=market_data,
        generation_time=generation_time,
        output_path=output_path,
        candidate_name=candidate_name,
    )

    print(f"PDF generated successfully: {output_path}")

    recipient = input("Enter WhatsApp recipient phone number or chat/contact name: ")

    print("Sending PDF via WhatsApp Web...")
    send_pdf_via_whatsapp(
        pdf_path=output_path,
        recipient=recipient,
    )


if __name__ == "__main__":
    main()