import io
import requests
from typing import List, Dict
from pypdf import PdfReader
from playwright.sync_api import sync_playwright, Page
from src.auth import get_context, INTRANET_URL

# Time to wait for search results to load
SEARCH_TIMEOUT = 10000 

def extract_text_from_pdf(url: str, cookies: List[Dict]) -> str:
    """
    Downloads a PDF and extracts text from it using pypdf.
    """
    try:
        # Convert playwright cookies to requests cookies
        jar = requests.cookies.RequestsCookieJar()
        for cookie in cookies:
            jar.set(cookie['name'], cookie['value'], domain=cookie['domain'], path=cookie['path'])

        response = requests.get(url, cookies=jar, timeout=15)
        response.raise_for_status()
        
        with io.BytesIO(response.content) as f:
            reader = PdfReader(f)
            text = "\n".join([page.extract_text() for page in reader.pages])
            return text
    except Exception as e:
        print(f"Error extracting PDF {url}: {e}")
        return ""

def extract_text_from_html(page: Page) -> str:
    """
    Extracts readable text from the current page body.
    """
    # Simply getting the text content of the body, could be refined to target main content div
    return page.evaluate("document.body.innerText")

def search_and_extract(query: str) -> List[Dict[str, str]]:
    """
    Performs a search on the intranet and extracts content from top results.
    Returns a list of dicts with 'url' and 'content'.
    """
    results_data = []
    
    with sync_playwright() as p:
        try:
            context = get_context(p)
            page = context.new_page()
            
            print("Navigating to dashboard...")
            page.goto(INTRANET_URL)
            
            # 1. Perform Search
            # We assume there is a generic search bar. This selector might need tuning.
            # Common Liferay/portal selectors: input[name='q'], input[name='keywords'], .search-bar input
            print(f"Searching for: {query}")
            
            # Specific selector for URV Liferay Intranet
            search_input = page.locator(".search-portlet-keywords-input").first
            
            if not search_input.is_visible():
                 search_input = page.get_by_placeholder("Cerca", exact=False).first
            
            if search_input.is_visible():
                search_input.fill(query)
                search_input.press("Enter")
                
                # Wait for results
                # After pressing enter, we expect a navigation or a reload.
                # Liferay search results usually appear on the same page (refreshed) or a new URL.
                page.wait_for_load_state("networkidle")
                
                # 2. Extract Result Links
                # We target links inside the result rows
                # Liferay 7.x usually uses data-qa-id="rowItemContent" for result rows
                links = page.locator("div[data-qa-id='rowItemContent'] a").all()
                candidate_urls = []
                
                for link in links:
                    url = link.get_attribute("href")
                    # text = link.inner_text()
                    
                    if url and url.startswith("http") and url not in candidate_urls:
                        # Filter out common junk (logout, profile, etc) if possible
                        if "logout" in url or "login" in url:
                            continue
                        candidate_urls.append(url)
                        
                    if len(candidate_urls) >= 3:
                        break
                
                # If no specific Liferay rows found, fallback to generic approach (but stricter)
                if not candidate_urls:
                     print("No specific result rows found, falling back to generic search...")
                     # Fallback code if needed, or just leave empty to avoid garbage
                
                print(f"Found {len(candidate_urls)} potential results.")
                
                # 3. Visit and Extract Content
                cookies = context.cookies()
                
                for url in candidate_urls:
                    print(f"Processing: {url}")
                    try:
                        # Check if it's a PDF (ignoring query params)
                        clean_url = url.split('?')[0].lower()
                        if clean_url.endswith(".pdf") or "download=true" in url:
                             # For download links, we might need a different approach or just treat as PDF
                             # For now, let's try treating as PDF if it looks like one
                             content = extract_text_from_pdf(url, cookies)
                             if content:
                                 results_data.append({"url": url, "content": content[:5000]})
                        else:
                            # Visit HTML page
                            new_page = context.new_page()
                            new_page.goto(url)
                            content = extract_text_from_html(new_page)
                            results_data.append({"url": url, "content": content[:5000]})
                            new_page.close()
                    except Exception as e:
                        print(f"Failed to process {url}: {e}")
                        
            else:
                print("Could not locate search bar on the page.")
                
            context.close()
            
        except FileNotFoundError:
            print("Please run login first.")
            return []
        except Exception as e:
            print(f"Search failed: {e}")
            return []
            
    return results_data
