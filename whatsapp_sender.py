import os
import re
from playwright.sync_api import sync_playwright, TimeoutError as PlaywrightTimeoutError


def looks_like_phone_number(text):
    """
    Check whether user input looks like a phone number.

    Example accepted inputs:
    +852 9061 7605
    85290617605
    """
    digits = re.sub(r"\D", "", text)
    return len(digits) >= 8 and any(char.isdigit() for char in text)


def clean_phone_number(phone_number):
    """
    Convert phone number into WhatsApp URL format.

    Example:
    +852 9061 7605 -> 85290617605
    """
    return re.sub(r"\D", "", phone_number)


def wait_for_whatsapp_ready(page):
    """
    Wait until WhatsApp Web is loaded.
    """
    try:
        page.wait_for_selector("div[contenteditable='true']", timeout=120000)
        print("WhatsApp Web loaded.")
        return True
    except PlaywrightTimeoutError:
        print("WhatsApp Web did not finish loading within 120 seconds.")
        print("Please scan the QR code if needed, then run the script again.")
        return False


def open_chat_by_phone(page, recipient):
    """
    Open a WhatsApp chat directly by phone number.
    """
    phone = clean_phone_number(recipient)
    whatsapp_url = f"https://web.whatsapp.com/send?phone={phone}"

    print(f"Opening WhatsApp chat by phone: {whatsapp_url}")
    page.goto(whatsapp_url, wait_until="domcontentloaded")

    try:
        page.wait_for_selector("footer div[contenteditable='true']", timeout=120000)
        print("Chat loaded by phone number.")
        return True
    except PlaywrightTimeoutError:
        print("Could not open chat by phone number.")
        print("Possible reasons:")
        print("1. The phone number is invalid.")
        print("2. The number is not available on WhatsApp.")
        print("3. WhatsApp Web loaded too slowly.")
        return False


def open_chat_by_name(page, recipient):
    """
    Open a WhatsApp chat by searching contact/group name.
    """
    print(f"Opening WhatsApp and searching chat by name: {recipient}")
    page.goto("https://web.whatsapp.com/", wait_until="domcontentloaded")

    if not wait_for_whatsapp_ready(page):
        return False

    try:
        search_boxes = page.locator("div[contenteditable='true']")
        search_boxes.first.click(timeout=30000)
        search_boxes.first.fill(recipient)
        page.wait_for_timeout(3000)

        page.get_by_text(recipient, exact=False).first.click(timeout=30000)
        page.wait_for_selector("footer div[contenteditable='true']", timeout=60000)

        print("Chat loaded by name.")
        return True

    except PlaywrightTimeoutError:
        print("Could not find/open the chat by name.")
        print("Try using the exact WhatsApp contact/group name, or use the phone number with country code.")
        return False


def click_attachment_button(page):
    """
    Click the plus/attachment button near the message input area.

    In the current WhatsApp Web UI, the plus button is usually at the bottom-left
    of the chat input area.
    """

    selectors = [
        "footer button:has(span[data-icon='plus'])",
        "footer button:has(span[data-icon='plus-rounded'])",
        "footer span[data-icon='plus']",
        "footer span[data-icon='plus-rounded']",
        "footer button[aria-label='Attach']",
        "footer button[aria-label='附件']",
        "footer button[title='Attach']",
        "footer button[title='附件']",
    ]

    for selector in selectors:
        try:
            locator = page.locator(selector).first
            if locator.count() > 0:
                locator.click(timeout=8000)
                print(f"Clicked attachment button using selector: {selector}")
                page.wait_for_timeout(1500)
                return True
        except Exception:
            continue

    # Fallback based on the current UI:
    # the plus button is usually the first button in the footer.
    try:
        footer_buttons = page.locator("footer button")
        if footer_buttons.count() > 0:
            footer_buttons.first.click(timeout=8000)
            print("Clicked the first footer button as fallback attachment button.")
            page.wait_for_timeout(1500)
            return True
    except Exception:
        pass

    print("Could not find the attachment button.")
    return False


def upload_pdf_and_send(page, absolute_pdf_path):
    """
    Click Document, handle the native file chooser through Playwright,
    upload the PDF, and send it.
    """

    try:
        print("Selecting Document option...")

        # Important:
        # Clicking Document opens a native Windows file chooser.
        # Playwright must capture it using expect_file_chooser().
        try:
            with page.expect_file_chooser(timeout=15000) as fc_info:
                page.get_by_text("Document", exact=True).first.click(timeout=8000)

            file_chooser = fc_info.value
            file_chooser.set_files(absolute_pdf_path)

            print("PDF selected through Playwright file chooser.")

        except Exception as error:
            print(f"Could not use Document file chooser. Reason: {error}")
            print("Trying direct file input fallback...")

            file_inputs = page.locator("input[type='file']")
            input_count = file_inputs.count()

            if input_count == 0:
                print("No file input found after opening the attachment menu.")
                return False

            uploaded = False

            for i in range(input_count):
                try:
                    file_inputs.nth(i).set_input_files(absolute_pdf_path)
                    uploaded = True
                    print(f"PDF selected for upload using file input index: {i}")
                    break
                except Exception:
                    continue

            if not uploaded:
                print("Could not set PDF file on any file input.")
                return False

        print("Waiting for PDF preview to appear...")
        page.wait_for_timeout(6000)

        print("Looking for send button...")

        send_selectors = [
            "span[data-icon='wds-ic-send-filled']",
            "span[data-icon='send']",
            "button:has(span[data-icon='wds-ic-send-filled'])",
            "button:has(span[data-icon='send'])",
            "div[role='button'][aria-label='Send']",
            "button[aria-label='Send']",
            "div[aria-label='Send']",
            "span[aria-label='Send']",
            "div[role='button'][aria-label='发送']",
            "button[aria-label='发送']",
            "div[aria-label='发送']",
            "span[aria-label='发送']",
        ]

        for selector in send_selectors:
            try:
                locator = page.locator(selector).first
                if locator.count() > 0:
                    locator.click(timeout=15000)
                    print(f"PDF sent successfully using selector: {selector}")
                    page.wait_for_timeout(3000)
                    return True
            except Exception:
                continue

        # Safer fallback: try pressing Enter when the PDF preview is focused.
        try:
            print("Trying Enter key as fallback...")
            page.keyboard.press("Enter")
            page.wait_for_timeout(3000)
            print("Pressed Enter. Please check whether the PDF was sent.")
            return True
        except Exception:
            pass

        print("Could not find or activate the send button. Please check the browser preview.")
        return False

    except Exception as error:
        print(f"Failed to upload/send PDF. Reason: {error}")
        return False


def send_pdf_via_whatsapp(pdf_path, recipient):
    """
    Send a PDF document through WhatsApp Web.

    recipient can be:
    - a phone number with country code, e.g. +852 9061 7605
    - a WhatsApp contact name or group name, e.g. Market Bot Test
    """

    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f"PDF file not found: {pdf_path}")

    absolute_pdf_path = os.path.abspath(pdf_path)

    with sync_playwright() as p:
        browser = p.chromium.launch_persistent_context(
            user_data_dir="whatsapp_session",
            headless=False,
            slow_mo=300,
        )

        page = browser.new_page()

        if looks_like_phone_number(recipient):
            chat_opened = open_chat_by_phone(page, recipient)
        else:
            chat_opened = open_chat_by_name(page, recipient)

        if not chat_opened:
            browser.close()
            return

        print("Uploading PDF...")

        if not click_attachment_button(page):
            print("Attachment button was not found automatically.")
            print("You can still manually attach the generated PDF from the output folder for the demo.")
            browser.close()
            return

        upload_pdf_and_send(page, absolute_pdf_path)

        page.wait_for_timeout(5000)
        browser.close()