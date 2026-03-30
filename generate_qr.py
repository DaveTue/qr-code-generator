import argparse
import qrcode


def generate_qr(data, output, size=10, border=4):
    qr = qrcode.QRCode(
        version=None,  # automatic size
        error_correction=qrcode.constants.ERROR_CORRECT_Q,
        box_size=size,
        border=border,
    )

    qr.add_data(data)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")
    img.save(output)

    print(f"✅ QR code saved as {output}")


def main():
    parser = argparse.ArgumentParser(description="Generate QR codes easily")

    parser.add_argument(
        "--data",
        required=True,
        help="Data to encode (URL, text, etc.)"
    )

    parser.add_argument(
        "--output",
        default="qrcode.png",
        help="Output file name (default: qrcode.png)"
    )

    parser.add_argument(
        "--size",
        type=int,
        default=10,
        help="Size of the QR code boxes (default: 10)"
    )

    parser.add_argument(
        "--border",
        type=int,
        default=4,
        help="Border size (default: 4)"
    )

    args = parser.parse_args()

    generate_qr(args.data, args.output, args.size, args.border)


if __name__ == "__main__":
    main()