from pathlib import Path
from playwright.sync_api import sync_playwright, BrowserContext

SESSION_FILE = Path("session.json")
INTRANET_URL = "https://intranet.urv.cat/group/intranet/"

def login() -> None:
    """
    Opens a browser for the user to log in to the URV Intranet via SSO.
    Saves the session state (cookies/storage) to 'session.json'.
    """
    print("Launching browser for authentication...")
    print("Please log in to the URV Intranet in the opened window.")
    
    with sync_playwright() as p:
        # Launch browser in visible mode for user interaction
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        
        try:
            page.goto(INTRANET_URL)
            
            # Wait for user to complete login (detect by URL change or specific element)
            # We'll wait until the URL matches the intranet home pattern or for a long timeout
            # The user might need 2FA, so we give plenty of time or wait for a specific success indicator
            print("Waiting for login to complete...")
            
            # URV Intranet usually redirects to a dashboard or main page after SSO.
            # We wait until the URL is exactly the intranet home or contains a success indicator.
            # Using a simple check: wait until we are on the intranet domain and NOT on the SSO page.
            # A robust way is to wait for a known element on the dashboard.
            # Since we don't know the exact DOM, we will wait for the URL to stabilize on the intranet main page.
            
            # Wait indefinitely (or long timeout) for the user to manually close the login process 
            # OR we can detect when we are back at the target URL.
            page.wait_for_url(INTRANET_URL, timeout=300000) # 5 minute timeout for login
            
            print("Login detected! Saving session...")
            
            # Save storage state (cookies, local storage)
            context.storage_state(path=SESSION_FILE)
            print(f"Session saved to {SESSION_FILE}")
            
        except Exception as e:
            print(f"Authentication failed or timed out: {e}")
        finally:
            browser.close()

def get_context(playwright_instance) -> BrowserContext:
    """
    Returns a browser context with the loaded session state.
    """
    if not SESSION_FILE.exists():
        raise FileNotFoundError("Session file not found. Please run login() first.")
        
    browser = playwright_instance.chromium.launch(headless=True)
    context = browser.new_context(storage_state=SESSION_FILE)
    return context

if __name__ == "__main__":
    login()
