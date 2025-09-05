import asyncio
import httpx
from playwright.async_api import async_playwright
from config.settings import GEMINI_API_KEY, GEMINI_API_URL

class DataFetcher:
    def __init__(self):
        self.playwright = None
        self.browser = None
        self.page = None
    
    async def start(self):
        """Start the browser"""
        self.playwright = await async_playwright().start()
        self.browser = await self.playwright.chromium.launch(headless=True)
        self.page = await self.browser.new_page()
    
    async def stop(self):
        """Stop the browser"""
        if self.browser:
            await self.browser.close()
        if self.playwright:
            await self.playwright.stop()
    
    async def fetch_data_from_any_source(self, query, goal_context=""):
        """
        AI-driven data fetching that can work with any website or source.
        Uses AI to determine the best approach for fetching information.
        """
        try:
            # Use AI to determine the best strategy for this query
            strategy = await self._determine_fetch_strategy(query, goal_context)
            
            if strategy['approach'] == 'wikipedia':
                return await self._fetch_wikipedia_data(strategy['subject'])
            elif strategy['approach'] == 'search_then_extract':
                return await self._search_and_extract(strategy['search_query'], strategy['target_info'])
            elif strategy['approach'] == 'direct_navigation':
                return await self._direct_navigation_extract(strategy['url'], strategy['target_info'])
            else:
                # Default to Wikipedia as fallback
                return await self._fetch_wikipedia_data(query)
                
        except Exception as e:
            print(f"Error in AI-driven data fetching: {e}")
            # Fallback to simple Wikipedia search
            return await self._fetch_wikipedia_data(query)
    
    async def _determine_fetch_strategy(self, query, goal_context):
        """Use AI to determine the best data fetching strategy"""
        if not GEMINI_API_KEY:
            return {"approach": "wikipedia", "subject": query}
        
        prompt = f"""
Analyze this data fetching request and determine the best strategy:

Query: {query}
Goal Context: {goal_context}

Available strategies:
1. wikipedia - Go directly to Wikipedia page
2. search_then_extract - Search on a platform then extract data
3. direct_navigation - Go directly to a specific website

For each strategy, consider:
- What type of information is being requested?
- What would be the most reliable source?
- How can we get the most comprehensive information?

Respond with JSON in this format:
{{
    "approach": "wikipedia|search_then_extract|direct_navigation",
    "subject": "main topic to research",
    "search_query": "search terms if using search approach",
    "url": "direct URL if using direct navigation",
    "target_info": "specific information to look for"
}}

Example responses:
{{"approach": "wikipedia", "subject": "Albert Einstein"}}
{{"approach": "search_then_extract", "search_query": "latest news about Tesla stock", "target_info": "current stock price and recent news"}}
"""
        
        try:
            payload = {"contents": [{"parts": [{"text": prompt}]}]}
            async with httpx.AsyncClient() as client:
                resp = await client.post(
                    f"{GEMINI_API_URL}?key={GEMINI_API_KEY}",
                    json=payload,
                    timeout=30.0
                )
                resp.raise_for_status()
                data = resp.json()
                
                if 'candidates' in data and len(data['candidates']) > 0:
                    response_text = data['candidates'][0]['content']['parts'][0]['text']
                    import json
                    import re
                    json_match = re.search(r'\{.*\}', response_text, re.DOTALL)
                    if json_match:
                        return json.loads(json_match.group(0))
        except Exception as e:
            print(f"Strategy determination failed: {e}")
        
        # Fallback strategy
        return {"approach": "wikipedia", "subject": query}
    
    async def _fetch_wikipedia_data(self, subject):
        """Fetch data from Wikipedia"""
        try:
            search_url = f"https://en.wikipedia.org/wiki/{subject.replace(' ', '_')}"
            await self.page.goto(search_url, timeout=15000)
            await self.page.wait_for_timeout(2000)
            
            content = await self.page.evaluate("""
                () => {
                    const content = document.querySelector('#mw-content-text .mw-parser-output');
                    if (!content) return null;
                    
                    const paragraphs = content.querySelectorAll('p');
                    let text = '';
                    
                    for (let i = 0; i < Math.min(5, paragraphs.length); i++) {
                        const p = paragraphs[i];
                        if (p.textContent.trim().length > 50) {
                            text += p.textContent.trim() + '\\n\\n';
                        }
                    }
                    
                    return {
                        title: document.title,
                        text: text,
                        url: window.location.href,
                        source: 'Wikipedia'
                    };
                }
            """)
            return content
        except Exception as e:
            print(f"Wikipedia fetch error: {e}")
            return None
    
    async def _search_and_extract(self, search_query, target_info):
        """Search for information and extract relevant data"""
        try:
            # Use Google search as a starting point
            search_url = f"https://www.google.com/search?q={search_query.replace(' ', '+')}"
            await self.page.goto(search_url, timeout=15000)
            await self.page.wait_for_timeout(2000)
            
            # Extract search results
            content = await self.page.evaluate("""
                () => {
                    const results = document.querySelectorAll('[data-ved] h3');
                    let text = 'Search Results:\\n';
                    
                    for (let i = 0; i < Math.min(5, results.length); i++) {
                        const result = results[i];
                        if (result.textContent) {
                            text += '- ' + result.textContent.trim() + '\\n';
                        }
                    }
                    
                    return {
                        title: document.title,
                        text: text,
                        url: window.location.href,
                        source: 'Google Search'
                    };
                }
            """)
            return content
        except Exception as e:
            print(f"Search and extract error: {e}")
            return None
    
    async def _direct_navigation_extract(self, url, target_info):
        """Navigate directly to a URL and extract information"""
        try:
            await self.page.goto(url, timeout=15000)
            await self.page.wait_for_timeout(2000)
            
            content = await self.page.evaluate("""
                () => {
                    // Try to extract main content from various common selectors
                    const selectors = ['main', '[role="main"]', '.content', '#content', 'article', '.article'];
                    let text = '';
                    
                    for (const selector of selectors) {
                        const element = document.querySelector(selector);
                        if (element) {
                            const paragraphs = element.querySelectorAll('p');
                            for (let i = 0; i < Math.min(3, paragraphs.length); i++) {
                                if (paragraphs[i].textContent.trim().length > 50) {
                                    text += paragraphs[i].textContent.trim() + '\\n\\n';
                                }
                            }
                            break;
                        }
                    }
                    
                    return {
                        title: document.title,
                        text: text || 'Could not extract main content',
                        url: window.location.href,
                        source: 'Direct Navigation'
                    };
                }
            """)
            return content
        except Exception as e:
            print(f"Direct navigation error: {e}")
            return None

    async def fetch_person_data(self, person_name):
        """Legacy method - now uses AI-driven approach"""
        return await self.fetch_data_from_any_source(person_name, f"Get information about the person {person_name}")

    async def summarize_with_llm(self, data, query):
        """Enhanced AI summarization that adapts to different types of content"""
        if not GEMINI_API_KEY:
            return f"Summary not available (no API key). Raw data about {query}:\n{data['text'][:500]}..."
        
        prompt = f"""
Please provide a comprehensive yet concise summary of this information:

Query: {query}
Source: {data.get('source', 'Unknown')}
Content: {data['text']}

Instructions:
1. Provide 3-5 key bullet points covering the most important information
2. Focus on answering what the user was likely looking for
3. Include relevant facts, dates, achievements, or current status
4. Keep each point informative but concise
5. If this is about a person, include: who they are, what they're known for, key achievements, personal background

Format as clear bullet points with the most important information first.
"""
        
        try:
            payload = {"contents": [{"parts": [{"text": prompt}]}]}
            
            async with httpx.AsyncClient() as client:
                resp = await client.post(
                    f"{GEMINI_API_URL}?key={GEMINI_API_KEY}",
                    json=payload,
                    timeout=30.0
                )
                resp.raise_for_status()
                response_data = resp.json()
                
                if 'candidates' in response_data and len(response_data['candidates']) > 0:
                    summary = response_data['candidates'][0]['content']['parts'][0]['text']
                    return summary
                else:
                    return f"Could not generate summary for {query}"
                    
        except Exception as e:
            return f"Summary generation failed: {e}\nRaw data: {data['text'][:300]}..."

    async def fetch_and_display(self, query, goal_context=""):
        """Enhanced fetch and display that works with any type of query"""
        print(f"🔍 Fetching data about: {query}")
        if goal_context:
            print(f"📋 Context: {goal_context}")
        
        data = await self.fetch_data_from_any_source(query, goal_context)
        
        if not data or not data.get('text'):
            print(f"❌ Could not find reliable data about: {query}")
            return
        
        print(f"✅ Data found from: {data.get('source', 'Unknown')} - {data['url']}")
        print(f"📄 Title: {data['title']}")
        print("\n" + "="*60)
        print(f"📝 SUMMARY FOR: {query.upper()}")
        print("="*60)
        
        # Generate enhanced summary
        summary = await self.summarize_with_llm(data, query)
        print(summary)
        
        print("\n" + "-"*60)
        print(f"🔗 Source: {data.get('source', 'Unknown')} - {data['url']}")
        print("-"*60)

async def main():
    """Main function for standalone usage"""
    fetcher = DataFetcher()
    
    try:
        await fetcher.start()
        
        print("AI-Driven Data Fetcher Tool")
        print("Enter any query to get information about it")
        print("Type 'exit' to quit\n")
        
        while True:
            query = input("Enter your query: ").strip()
            if query.lower() == 'exit':
                break
            
            if query:
                await fetcher.fetch_and_display(query)
                print("\n")
            else:
                print("Please enter a valid query")
    
    except KeyboardInterrupt:
        print("\nExiting...")
    
    finally:
        await fetcher.stop()

if __name__ == "__main__":
    asyncio.run(main())
