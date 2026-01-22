import argparse
import sys
from src import auth, scraper, llm

def main():
    parser = argparse.ArgumentParser(description="URV Intranet AI Assistant")
    parser.add_argument("query", nargs="?", help="The natural language query")
    parser.add_argument("--login", action="store_true", help="Force a new login session")
    args = parser.parse_args()

    # 1. Handle Authentication
    session_exists = auth.SESSION_FILE.exists()
    
    if args.login or not session_exists:
        print("Initiating login sequence...")
        auth.login()
        if not auth.SESSION_FILE.exists():
            print("Login failed or was cancelled. Exiting.")
            sys.exit(1)

    # 2. Get Query
    query = args.query
    if not query:
        query = input("Enter your question about the URV Intranet: ")
    
    if not query.strip():
        print("No query provided. Exiting.")
        sys.exit(0)

    # 3. Search and Scrape
    print(f"\nSearching intranet for: '{query}'...")
    results = scraper.search_and_extract(query)
    
    if not results:
        print("No results found or search failed.")
        sys.exit(0)

    print(f"found {len(results)} relevant documents. Analyzing...")

    # 4. Generate Answer
    answer = llm.get_answer(query, results)
    
    print("\n" + "="*50)
    print("ANSWER:")
    print("="*50)
    print(answer)
    print("="*50 + "\n")

if __name__ == "__main__":
    main()
