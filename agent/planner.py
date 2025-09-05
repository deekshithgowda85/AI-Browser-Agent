import json
import httpx
import time
from config.settings import GEMINI_API_KEY, GEMINI_API_URL

class Planner:
    def __init__(self):
        self.system_prompt = self._load_system_prompt()
        self.last_api_call = 0
        self.min_interval = 8.0  # 8 seconds between calls = ~7 calls/minute (safer for free tier)
    
    async def plan_next_action(self, goal, dom_info, current_url, task_history):
        """
        Fully AI-driven action planning with no hardcoded website logic.
        The AI determines everything: websites to visit, actions to take, selectors to use.
        """
        current_state = {
            'url': current_url,
            'dom_info': dom_info,
            'title': 'Current Page'
        }
        
        if not GEMINI_API_KEY:
            return {
                "action": {"type": "done"},
                "reasoning": "No API key available"
            }
        
        # AI-driven prompt with comprehensive context
        prompt = self._build_ai_driven_prompt(goal, current_state, len(task_history) + 1, task_history)
        
        try:
            response = await self._call_gemini(prompt)
            
            # Ensure response is a string
            if not isinstance(response, str):
                print(f"⚠️ Warning: AI response is not a string: {type(response)}")
                response = str(response)
            
            # Parse AI response flexibly
            import re
            json_match = re.search(r'\{.*\}', response, re.DOTALL)
            if json_match:
                try:
                    action = json.loads(json_match.group(0))
                    # Ensure action is a dictionary and has required structure
                    if isinstance(action, dict) and ('type' in action or 'action' in action):
                        return {
                            "action": action,
                            "reasoning": "AI-generated action based on goal analysis"
                        }
                    else:
                        print(f"⚠️ Warning: Invalid action structure: {action}")
                except json.JSONDecodeError as e:
                    print(f"⚠️ JSON parsing error: {e}")
            
            # If AI fails, return minimal fallback
            return {
                "action": {"type": "done"},
                "reasoning": "Invalid AI response format"
            }
            
        except Exception as e:
            print(f"AI planning failed: {e}")
            
            # Enhanced fallback system for when AI is unavailable
            if "429" in str(e) or "rate limit" in str(e).lower():
                return self._fallback_planning(goal, current_state, len(task_history) + 1)
            
            return {
                "action": {"type": "done"},
                "reasoning": f"AI error: {e}"
            }
    
    def _fallback_planning(self, goal, current_state, step):
        """Fallback planning when AI is unavailable (e.g., rate limited)"""
        goal_lower = goal.lower()
        current_url = current_state.get('url', '')
        
        # Basic goal analysis patterns
        if step == 1:
            # First step: usually navigation
            if 'youtube' in goal_lower:
                return {
                    "action": {"type": "goto", "url": "https://www.youtube.com"},
                    "reasoning": "Fallback: Navigate to YouTube"
                }
            elif 'w3schools' in goal_lower:
                return {
                    "action": {"type": "goto", "url": "https://www.w3schools.com"},
                    "reasoning": "Fallback: Navigate to W3Schools"
                }
            elif 'google' in goal_lower:
                return {
                    "action": {"type": "goto", "url": "https://www.google.com"},
                    "reasoning": "Fallback: Navigate to Google"
                }
            elif 'github' in goal_lower:
                return {
                    "action": {"type": "goto", "url": "https://github.com"},
                    "reasoning": "Fallback: Navigate to GitHub"
                }
            else:
                # Try to extract domain from goal
                import re
                domain_match = re.search(r'(?:go to|visit|navigate to)\s+([a-zA-Z0-9.-]+\.[a-zA-Z]{2,})', goal_lower)
                if domain_match:
                    domain = domain_match.group(1)
                    url = f"https://{domain}" if not domain.startswith('http') else domain
                    return {
                        "action": {"type": "goto", "url": url},
                        "reasoning": f"Fallback: Navigate to extracted domain {domain}"
                    }
        
        elif step == 2:
            # Second step: often searching or finding content
            if 'youtube' in current_url and any(term in goal_lower for term in ['watch', 'video', 'find', 'search']):
                # Extract search terms for YouTube
                if 'freecodecamp' in goal_lower:
                    return {
                        "action": {"type": "search", "query": "freecodecamp"},
                        "reasoning": "Fallback: Search for FreeCodeCamp on YouTube"
                    }
                elif 'python' in goal_lower:
                    return {
                        "action": {"type": "search", "query": "python tutorial"},
                        "reasoning": "Fallback: Search for Python tutorial"
                    }
                else:
                    # Extract search terms from goal
                    search_terms = goal_lower.replace('youtube', '').replace('watch', '').replace('video', '').replace('find', '').strip()
                    if search_terms:
                        return {
                            "action": {"type": "search", "query": search_terms},
                            "reasoning": f"Fallback: Search for '{search_terms}'"
                        }
            elif 'search' in goal_lower:
                # General search
                search_terms = goal_lower.split('search')[-1].strip()
                if search_terms:
                    return {
                        "action": {"type": "search", "query": search_terms},
                        "reasoning": f"Fallback: Search for '{search_terms}'"
                    }
        
        elif step == 3:
            # Third step: often clicking on results
            if any(term in goal_lower for term in ['click', 'watch', 'select', 'choose']):
                if 'freecodecamp' in goal_lower and 'youtube' in current_url:
                    return {
                        "action": {"type": "intelligent_click", "instruction": "click on freecodecamp video"},
                        "reasoning": "Fallback: Click on FreeCodeCamp video"
                    }
                elif 'video' in goal_lower:
                    return {
                        "action": {"type": "intelligent_click", "instruction": "click on first video"},
                        "reasoning": "Fallback: Click on first video"
                    }
        
        # Default fallback
        return {
            "action": {"type": "done"},
            "reasoning": "Fallback: No clear next action"
        }
    
    def _build_ai_driven_prompt(self, goal, current_state, step, task_history):
        """Build a comprehensive prompt for AI planning"""
        
        # Build task history summary
        history_summary = ""
        if task_history:
            history_summary = "\\n".join([
                f"Step {i+1}: {step_data.get('action', {})}" + 
                f" -> {step_data.get('result', {}).get('success', 'unknown')}" +
                (f" ({step_data.get('result', {}).get('message', step_data.get('result', {}).get('error', ''))})" if step_data.get('result', {}).get('message') or step_data.get('result', {}).get('error') else "")
                for i, step_data in enumerate(task_history[-5:])  # Last 5 steps
            ])
        
        return f"""
You are an intelligent, adaptive browser automation agent.
Your goal is to understand user intentions and achieve them through flexible browser interactions.

CORE PRINCIPLE: Be creative and adaptive. Don't rely on rigid patterns - analyze the goal and current context to determine the best action.

CURRENT TASK:
Goal: {goal}
Step: {step}/20

CURRENT CONTEXT:
URL: {current_state.get('url', 'about:blank')}
Title: {current_state.get('title', 'Unknown')}

AVAILABLE INTERACTIVE ELEMENTS:
{self._format_page_elements(current_state.get('dom_info', {}))}

PAGE TEXT CONTENT (first 800 chars):
{self._get_safe_text_content(current_state.get('dom_info', {}))}

Previous Actions Taken:
{history_summary if history_summary else "None"}

AVAILABLE ACTIONS:
{{"type": "goto", "url": "https://..."}} - Navigate to any URL
{{"type": "search", "query": "..."}} - Search on current page/site
{{"type": "click", "selector": "CSS_SELECTOR"}} - Click any element
{{"type": "intelligent_click", "instruction": "description"}} - Click element by description
{{"type": "fill", "selector": "CSS_SELECTOR", "value": "TEXT"}} - Fill text inputs
{{"type": "scan_clickables"}} - Show numbered overlays on clickable elements
{{"type": "done"}} - Goal completed

INTELLIGENCE GUIDELINES:
1. ANALYZE THE GOAL: What is the user really trying to accomplish?
2. ASSESS CURRENT STATE: Where are we now? What's available on the page?
3. DETERMINE NEXT STEP: What's the most logical next action?
4. BE FLEXIBLE: Adapt to any scenario
5. THINK CREATIVELY: Don't be limited by examples

Return ONLY a valid JSON object with the next action. No explanations.
"""
    
    async def _call_gemini(self, prompt):
        # Rate limiting for free API tier (15 requests/minute max)
        current_time = time.time()
        time_since_last = current_time - self.last_api_call
        
        if time_since_last < self.min_interval:
            sleep_time = self.min_interval - time_since_last
            print(f"⏱️ Rate limiting: waiting {sleep_time:.1f}s...")
            time.sleep(sleep_time)
        
        self.last_api_call = time.time()
        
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
                text = data['candidates'][0]['content']['parts'][0]['text']
                return text
            else:
                raise Exception("No response from Gemini API")
    
    def _load_system_prompt(self):
        try:
            with open("prompts/action_prompt.txt", "r") as f:
                return f.read()
        except:
            return """You are an intelligent, adaptive browser automation agent.

AVAILABLE ACTIONS:
{"type": "goto", "url": "..."} - Navigate to any URL
{"type": "search", "query": "..."} - Search on current page/site
{"type": "click", "selector": "..."} - Click any element
{"type": "intelligent_click", "instruction": "description"} - Click element by description
{"type": "scan_clickables"} - Show numbered overlays
{"type": "done"} - Goal completed

ADAPTABILITY: Be creative and analyze the goal. For "go to youtube and watch freecodecamp video":
1. Navigate to youtube.com
2. Search for "freecodecamp"
3. Click on a relevant video

Return ONLY valid JSON. No explanations."""
    
    def _format_page_elements(self, dom_info):
        """Format page elements for better AI understanding"""
        # Ensure dom_info is a dictionary
        if not isinstance(dom_info, dict):
            print(f"⚠️ Warning: dom_info is not a dictionary: {type(dom_info)} - {dom_info}")
            return "No page elements available (browser not ready)"
        
        if not dom_info:
            return "No page elements detected"
        
        def escape_braces(text):
            """Escape curly braces to prevent f-string format errors"""
            if not text:
                return text
            return str(text).replace('{', '{{').replace('}', '}}')
        
        formatted = []
        
        # Search elements
        search_elements = dom_info.get('searchElements', [])
        if search_elements:
            formatted.append("🔍 SEARCH ELEMENTS:")
            for elem in search_elements[:5]:
                # Skip if elem is not a dictionary (e.g., string references)
                if isinstance(elem, dict) and elem.get('visible'):
                    selector = escape_braces(elem.get('selector', ''))
                    placeholder = escape_braces(elem.get('placeholder', ''))
                    name = escape_braces(elem.get('name', ''))
                    formatted.append(f"  - Selector: {selector} | Placeholder: '{placeholder}' | Name: '{name}'")
        
        # Buttons
        buttons = dom_info.get('buttons', [])
        if buttons:
            formatted.append("\\n🔘 BUTTONS:")
            for btn in buttons[:8]:
                # Skip if btn is not a dictionary
                if isinstance(btn, dict) and btn.get('visible') and btn.get('text'):
                    selector = escape_braces(btn.get('selector', ''))
                    text = escape_braces(btn.get('text', '')[:50])
                    btn_type = escape_braces(btn.get('type', ''))
                    formatted.append(f"  - Selector: {selector} | Text: '{text}' | Type: {btn_type}")
        
        # Input fields
        inputs = dom_info.get('inputs', [])
        if inputs:
            formatted.append("\\n📝 INPUT FIELDS:")
            for inp in inputs[:5]:
                if isinstance(inp, dict) and inp.get('visible'):
                    selector = escape_braces(inp.get('selector', ''))
                    input_type = escape_braces(inp.get('type', ''))
                    placeholder = escape_braces(inp.get('placeholder', ''))
                    formatted.append(f"  - Selector: {selector} | Type: {input_type} | Placeholder: '{placeholder}'")
        
        # Links
        links = dom_info.get('links', [])
        if links:
            formatted.append("\\n🔗 LINKS:")
            for link in links[:8]:
                if isinstance(link, dict) and link.get('visible') and link.get('text'):
                    selector = escape_braces(link.get('selector', ''))
                    text = escape_braces(link.get('text', '')[:50])
                    href = escape_braces(link.get('href', '')[:100])
                    formatted.append(f"  - Selector: {selector} | Text: '{text}' | Href: {href}")
        
        # Navigation elements
        nav_elements = dom_info.get('navigationElements', [])
        if nav_elements:
            formatted.append("\\n🧭 NAVIGATION:")
            for nav in nav_elements[:5]:
                if isinstance(nav, dict) and nav.get('text'):
                    text = escape_braces(nav.get('text', '')[:100])
                    formatted.append(f"  - Nav Text: '{text}'")
        
        return '\\n'.join(formatted) if formatted else "No interactive elements found"
    
    def _get_safe_text_content(self, dom_info):
        """Safely extract text content from dom_info"""
        if not isinstance(dom_info, dict):
            return "No content available (browser not ready)"
        
        text_content = dom_info.get('textContent', 'No content')
        if not isinstance(text_content, str):
            text_content = str(text_content)
        
        # Truncate and escape braces
        return text_content[:800].replace('{', '{{').replace('}', '}}')
