import asyncio
from playwright.async_api import async_playwright, Page
import json

class AIExecutor:
    def __init__(self):
        self.browser = None
        self.page = None
        self.playwright = None
    
    async def setup(self):
        """Initialize browser and page"""
        self.playwright = await async_playwright().start()
        self.browser = await self.playwright.chromium.launch(headless=False)
        self.page = await self.browser.new_page()
        return {"success": True, "message": "Browser setup complete"}
    
    async def cleanup(self):
        """Close browser and cleanup"""
        try:
            if self.browser:
                await self.browser.close()
            if self.playwright:
                await self.playwright.stop()
            return {"success": True, "message": "Browser cleanup complete"}
        except Exception as e:
            return {"success": False, "error": f"Cleanup failed: {e}"}
    
    async def execute_action(self, action):
        """
        Execute any AI-generated action dynamically.
        No hardcoded limitations - the AI determines everything.
        """
        try:
            # Ensure action is a dictionary
            if not isinstance(action, dict):
                print(f"⚠️ Warning: Action is not a dictionary: {type(action)} - {action}")
                return {"success": False, "error": f"Invalid action type: {type(action)}"}
            
            action_type = action.get('type') or action.get('action')
            
            if not action_type:
                print(f"⚠️ Warning: No action type specified in: {action}")
                return {"success": False, "error": "No action type specified"}
            
            print(f"🎯 Executing: {action_type}")
            
            if action_type == 'goto':
                return await self.handle_goto(action)
            elif action_type == 'search':
                return await self.handle_search(action)
            elif action_type == 'click':
                return await self.handle_click(action)
            elif action_type == 'intelligent_click':
                return await self.handle_intelligent_click(action)
            elif action_type == 'scan_clickables':
                return await self.handle_scan_clickables(action)
            elif action_type == 'fill':
                return await self.handle_fill(action)
            elif action_type == 'extract_data':
                return await self.handle_extract_data(action)
            elif action_type == 'ai_action':
                return await self.handle_ai_action(action)
            elif action_type == 'done':
                return {"success": True, "message": "Goal completed"}
            else:
                # Try to handle unknown action types dynamically
                return await self.handle_dynamic_action(action)
                
        except Exception as e:
            return {"success": False, "error": f"Action execution failed: {e}"}
    
    async def handle_goto(self, action):
        """Navigate to any URL specified by AI"""
        try:
            url = action.get('url')
            if not url:
                return {"success": False, "error": "No URL provided"}
            
            await self.page.goto(url, wait_until='domcontentloaded', timeout=30000)
            # Wait a bit for dynamic content
            await asyncio.sleep(2)
            
            current_url = self.page.url
            title = await self.page.title()
            
            return {
                "success": True, 
                "message": f"Navigated to {current_url}",
                "url": current_url,
                "title": title
            }
        except Exception as e:
            return {"success": False, "error": f"Navigation failed: {e}"}
    
    async def handle_search(self, action):
        """AI-driven search functionality - let AI analyze the page and decide how to search"""
        try:
            query = action.get('query')
            if not query:
                return {"success": False, "error": "No search query provided"}
            
            # Enhanced AI-driven search with better JavaScript logic
            search_js = f"""
            // Advanced AI-driven search - analyze page comprehensively
            (function() {{
                const query = '{query}';
                
                // Step 1: Find all potential search inputs with comprehensive analysis
                const allElements = Array.from(document.querySelectorAll('input, textarea'));
                const searchInputs = allElements.filter(el => {{
                    // Check multiple attributes for search indicators
                    const attributes = [
                        el.placeholder, el.name, el.id, el.className,
                        el.getAttribute('aria-label'), el.getAttribute('title'),
                        el.getAttribute('data-testid'), el.getAttribute('role')
                    ].join(' ').toLowerCase();
                    
                    const searchKeywords = ['search', 'query', 'find', 'lookup', 'q'];
                    const hasSearchKeyword = searchKeywords.some(keyword => attributes.includes(keyword));
                    
                    // Also check if it's a search type input
                    const isSearchType = el.type === 'search';
                    
                    // Check if it's visible and enabled
                    const isVisible = el.offsetParent !== null && el.style.display !== 'none';
                    const isEnabled = !el.disabled;
                    
                    return (hasSearchKeyword || isSearchType) && isVisible && isEnabled;
                }});
                
                // If no specific search inputs found, try any visible text input
                if (searchInputs.length === 0) {{
                    const textInputs = allElements.filter(el => 
                        (el.type === 'text' || el.type === '' || !el.type) && 
                        el.offsetParent !== null && !el.disabled
                    );
                    searchInputs.push(...textInputs);
                }}
                
                if (searchInputs.length === 0) {{
                    return ({{ success: false, error: 'No suitable search inputs found' }});
                }}
                
                // Step 2: Select the best search input (prioritize search-specific ones)
                const bestInput = searchInputs.find(el => {{
                    const attrs = [el.placeholder, el.name, el.id].join(' ').toLowerCase();
                    return attrs.includes('search') || el.type === 'search';
                }}) || searchInputs[0];
                
                // Step 3: Fill the search input
                bestInput.focus();
                bestInput.value = '';
                bestInput.value = query;
                
                // Trigger input events to ensure the site recognizes the input
                bestInput.dispatchEvent(new Event('input', {{ bubbles: true }}));
                bestInput.dispatchEvent(new Event('change', {{ bubbles: true }}));
                
                // Step 4: Find and trigger search submission with advanced logic
                let submitted = false;
                
                // First, try to find the form and look for submit buttons
                const form = bestInput.closest('form');
                if (form) {{
                    // Look for buttons in the form that could be search buttons
                    const formButtons = Array.from(form.querySelectorAll('button, input[type="submit"], input[type="button"]'));
                    
                    for (const btn of formButtons) {{
                        const btnAttributes = [
                            btn.textContent, btn.value, btn.title,
                            btn.getAttribute('aria-label'), btn.className, btn.id
                        ].join(' ').toLowerCase();
                        
                        // Check if this looks like a search/submit button
                        const searchButtonKeywords = ['search', 'submit', 'go', 'find', 'lookup'];
                        const isSubmitType = btn.type === 'submit';
                        
                        if (isSubmitType || searchButtonKeywords.some(keyword => btnAttributes.includes(keyword))) {{
                            try {{
                                btn.click();
                                submitted = true;
                                break;
                            }} catch (e) {{
                                console.log('Button click failed:', e);
                            }}
                        }}
                    }}
                }}
                
                // If no button worked, try submitting the form directly
                if (!submitted && form) {{
                    try {{
                        form.submit();
                        submitted = true;
                    }} catch (e) {{
                        console.log('Form submit failed:', e);
                    }}
                }}
                
                // Last resort: press Enter on the input
                if (!submitted) {{
                    try {{
                        bestInput.dispatchEvent(new KeyboardEvent('keydown', {{ 
                            key: 'Enter', 
                            keyCode: 13, 
                            bubbles: true, 
                            cancelable: true 
                        }}));
                        bestInput.dispatchEvent(new KeyboardEvent('keyup', {{ 
                            key: 'Enter', 
                            keyCode: 13, 
                            bubbles: true, 
                            cancelable: true 
                        }}));
                        submitted = true;
                    }} catch (e) {{
                        console.log('Enter key failed:', e);
                    }}
                }}
                
                return ({{ 
                    success: submitted, 
                    message: submitted ? 'Search submitted for "{query}" using input: ' + (bestInput.placeholder || bestInput.name || bestInput.id || 'unknown') : 'Could not submit search',
                    inputUsed: bestInput.placeholder || bestInput.name || bestInput.id || 'unknown'
                }});
            }})();
            """
            
            ai_result = await self.handle_ai_action({
                'type': 'ai_action',
                'javascript': search_js,
                'description': f'AI-driven search for: {query}'
            })
            
            if ai_result.get('success'):
                # Wait for page to load after search
                await self.page.wait_for_load_state('networkidle', timeout=10000)
                return {"success": True, "message": f"AI successfully searched for: {query}"}
            else:
                return {"success": False, "error": f"AI search failed: {ai_result.get('error', 'Unknown error')}"}
            
        except Exception as e:
            return {"success": False, "error": f"AI search failed: {e}"}
    
    async def handle_click(self, action):
        """Intelligent click using comprehensive element analysis"""
        try:
            selector = action.get('selector')
            description = action.get('description', 'element')
            instruction = action.get('instruction', '')  # New: specific instruction for what to click
            
            if not selector and not instruction:
                return {"success": False, "error": "No selector or instruction provided"}
            
            # If we have an instruction but no selector, find the best element
            if instruction and not selector:
                page_info = await self.get_page_info()
                clickables = page_info.get('dom_info', {}).get('allClickables', [])
                
                # AI-powered element matching based on instruction
                best_match = self._find_best_clickable_match(clickables, instruction)
                if best_match:
                    selector = best_match['selector']
                    description = best_match['text'][:50] or best_match['tag']
                    print(f"🎯 Auto-selected element: {description} using selector: {selector}")
                else:
                    return {"success": False, "error": f"No clickable element found matching instruction: {instruction}"}
            
            # Enhanced element detection with multiple fallback strategies
            element = None
            strategies = [
                selector,  # Original selector
                f"{selector}:visible" if selector else None,  # Ensure visible
                selector.replace(':nth-of-type', ':nth-child') if selector and ':nth-of-type' in selector else None,  # Alternative selector
            ]
            
            for strategy in [s for s in strategies if s]:
                try:
                    element = await self.page.wait_for_selector(strategy, timeout=5000)
                    if element and await element.is_visible():
                        break
                except:
                    continue
            
            if not element:
                return {"success": False, "error": f"Element not found or not visible: {selector}"}
            
            # Enhanced clicking with scroll-into-view
            try:
                await element.scroll_into_view_if_needed()
                await element.click()
                await asyncio.sleep(1)  # Wait for action to complete
                
                return {"success": True, "message": f"Clicked {description}"}
            except Exception as click_error:
                # Fallback: try JavaScript click if regular click fails
                try:
                    await element.evaluate("el => el.click()")
                    return {"success": True, "message": f"Clicked {description} (JavaScript fallback)"}
                except:
                    return {"success": False, "error": f"Click failed: {click_error}"}
            
        except Exception as e:
            return {"success": False, "error": f"Click operation failed: {e}"}
    
    def _find_best_clickable_match(self, clickables, instruction):
        """Find the best clickable element matching the instruction"""
        instruction_lower = instruction.lower()
        
        # Scoring system for element matching
        scored_elements = []
        
        for element in clickables:
            # Ensure element is a dictionary
            if not isinstance(element, dict):
                print(f"⚠️ Warning: Clickable element is not a dictionary: {type(element)}")
                continue
                
            score = 0
            text = element.get('text', '').lower()
            aria_label = element.get('ariaLabel', '').lower()
            title = element.get('title', '').lower()
            class_name = element.get('className', '').lower()
            
            # Text content matching (highest priority)
            if instruction_lower in text:
                score += 100
            elif any(word in text for word in instruction_lower.split()):
                score += 50
            
            # Aria label matching
            if instruction_lower in aria_label:
                score += 80
            elif any(word in aria_label for word in instruction_lower.split()):
                score += 40
            
            # Title matching
            if instruction_lower in title:
                score += 60
            elif any(word in title for word in instruction_lower.split()):
                score += 30
            
            # Class name hints
            if any(word in class_name for word in instruction_lower.split()):
                score += 20
            
            # Element type bonuses
            if element.get('isButton') and any(word in instruction_lower for word in ['click', 'button', 'submit', 'press']):
                score += 30
            elif element.get('isLink') and any(word in instruction_lower for word in ['link', 'go to', 'navigate']):
                score += 30
            
            # Visibility and position bonuses
            if element.get('visible') and element.get('enabled'):
                score += 10
            
            if score > 0:
                scored_elements.append((score, element))
        
        # Return the highest scoring element
        if scored_elements:
            scored_elements.sort(key=lambda x: x[0], reverse=True)
            return scored_elements[0][1]
        
        return None
    
    async def handle_fill(self, action):
        """Fill input using AI-generated selector and value"""
        try:
            selector = action.get('selector')
            value = action.get('value')
            
            if not selector or value is None:
                return {"success": False, "error": "Missing selector or value"}
            
            element = await self.page.wait_for_selector(selector, timeout=10000)
            if not element:
                return {"success": False, "error": f"Element not found: {selector}"}
            
            await element.click()
            await element.fill(str(value))
            
            return {"success": True, "message": f"Filled field with: {value}"}
            
        except Exception as e:
            return {"success": False, "error": f"Fill failed: {e}"}
    
    async def handle_extract_data(self, action):
        """Extract data using AI-generated JavaScript"""
        try:
            javascript = action.get('javascript', '')
            description = action.get('description', 'data')
            
            if not javascript:
                # Fallback: extract text content from page
                javascript = """
                // Extract and clean page content
                const content = document.body.innerText || document.body.textContent || '';
                const lines = content.split('\\n').filter(line => line.trim().length > 0);
                const cleaned = lines.slice(0, 10).join('\\n'); // First 10 non-empty lines
                return cleaned;
                """
            
            # Execute the AI-generated JavaScript
            result = await self.page.evaluate(javascript)
            
            # Clean and format the result
            if isinstance(result, str):
                cleaned_result = self._clean_extracted_data(result)
                print(f"\n=== Extracted {description} ===")
                print(cleaned_result)
                print("=" * 40)
                
                return {"success": True, "message": f"Extracted {description}", "data": cleaned_result}
            else:
                print(f"\n=== Extracted {description} ===")
                print(json.dumps(result, indent=2))
                print("=" * 40)
                
                return {"success": True, "message": f"Extracted {description}", "data": result}
                
        except Exception as e:
            return {"success": False, "error": f"Data extraction failed: {e}"}
    
    async def handle_ai_action(self, action):
        """Execute complex AI-generated JavaScript actions"""
        try:
            javascript = action.get('javascript', '')
            description = action.get('description', 'custom action')
            
            if not javascript:
                return {"success": False, "error": "No JavaScript code provided"}
            
            result = await self.page.evaluate(javascript)
            
            return {
                "success": True, 
                "message": f"Executed {description}",
                "result": result
            }
            
        except Exception as e:
            return {"success": False, "error": f"AI action failed: {e}"}
    
    async def handle_dynamic_action(self, action):
        """Handle unknown action types dynamically"""
        try:
            # Log the unknown action for debugging
            print(f"Attempting dynamic action: {action}")
            
            # Try to infer action from the action data
            if 'url' in action:
                return await self.handle_goto(action)
            elif 'query' in action:
                return await self.handle_search(action)
            elif 'selector' in action and 'value' in action:
                return await self.handle_fill(action)
            elif 'selector' in action:
                return await self.handle_click(action)
            else:
                return {"success": False, "error": f"Unknown action type and unable to infer: {action}"}
                
        except Exception as e:
            return {"success": False, "error": f"Dynamic action failed: {e}"}
    
    def _clean_extracted_data(self, text):
        """Clean and format extracted text data"""
        if not text:
            return "No data extracted"
        
        # Remove extra whitespace and normalize
        lines = [line.strip() for line in text.split('\n') if line.strip()]
        
        # Remove duplicates while preserving order
        seen = set()
        unique_lines = []
        for line in lines:
            if line not in seen and len(line) > 3:  # Filter very short lines
                seen.add(line)
                unique_lines.append(line)
        
        # Limit to reasonable amount
        if len(unique_lines) > 15:
            unique_lines = unique_lines[:15]
            unique_lines.append("... (truncated for readability)")
        
        return '\n'.join(unique_lines)
    
    async def get_page_info(self):
        """Get current page information for AI planning"""
        try:
            if not self.page:
                return {
                    "url": "about:blank", 
                    "title": "No page", 
                    "dom_info": {
                        "searchElements": [],
                        "buttons": [],
                        "links": [],
                        "allClickables": [],
                        "textContent": "Browser not initialized"
                    }
                }
            
            url = self.page.url
            title = await self.page.title()
            
            # Get comprehensive clickable elements information for AI
            try:
                page_info = await self.page.evaluate("""
                    () => {
                        // Enhanced clickable elements detection for complex UIs (like Salesforce)
                        const allClickableSelectors = [
                        // Standard clickables
                        'button', 
                        'input[type="button"]', 
                        'input[type="submit"]', 
                        'a[href]',
                        '[role="button"]',
                        '[onclick]',
                        '[data-click]',
                        '[data-action]',
                        'div[role="button"]',
                        'span[role="button"]',
                        
                        // Common button classes
                        '.btn', '.button', '.Button',
                        '[class*="btn"]', '[class*="button"]', '[class*="Button"]',
                        
                        // Interactive elements
                        '[aria-label*="click" i]',
                        '[aria-label*="submit" i]',
                        '[tabindex="0"]',
                        '[tabindex="-1"]',
                        
                        // Salesforce and complex UI patterns
                        '.slds-button',
                        '[data-aura-class*="Button"]',
                        '[data-target-selection-name]',
                        '.forceActionLink',
                        '.uiButton',
                        '[data-recordid]',
                        '[data-navigation]',
                        
                        // Generic interactive patterns
                        'li[role="menuitem"]',
                        'div[role="menuitem"]',
                        '[role="option"]',
                        '[role="tab"]',
                        '[role="link"]',
                        '.clickable',
                        '[data-testid]',
                        
                        // Elements with cursor pointer
                        '*[style*="cursor: pointer"]',
                        '*[style*="cursor:pointer"]'
                    ];
                    
                    // Get all potentially clickable elements
                    const allClickables = [];
                    const addedElements = new Set();
                    
                    allClickableSelectors.forEach(selector => {
                        try {
                            const elements = Array.from(document.querySelectorAll(selector));
                            elements.forEach(el => {
                                if (!addedElements.has(el)) {
                                    allClickables.push(el);
                                    addedElements.add(el);
                                }
                            });
                        } catch (e) {
                            // Ignore invalid selectors
                        }
                    });
                    
                    // Also find elements that have click handlers or look clickable
                    const allElements = Array.from(document.querySelectorAll('*'));
                    allElements.forEach(el => {
                        if (addedElements.has(el)) return;
                        
                        // Check for click handlers
                        const hasClickHandler = el.onclick || 
                                              el.getAttribute('onclick') ||
                                              getComputedStyle(el).cursor === 'pointer';
                        
                        // Check for interactive text patterns
                        const text = el.textContent?.trim().toLowerCase() || '';
                        const interactiveWords = ['click', 'submit', 'save', 'cancel', 'continue', 'next', 'back', 'go', 'view', 'edit', 'delete', 'add', 'create', 'update'];
                        const looksInteractive = interactiveWords.some(word => text.includes(word)) && text.length < 100;
                        
                        if (hasClickHandler || looksInteractive) {
                            allClickables.push(el);
                            addedElements.add(el);
                        }
                    });
                    
                    // Enhanced selector generation
                    const generateSmartSelector = (element, index) => {
                        // Try ID first (most reliable)
                        if (element.id && element.id.length > 0) {
                            return '#' + element.id;
                        }
                        
                        // Try unique data attributes
                        const dataAttrs = ['data-target-selection-name', 'data-recordid', 'data-navigation', 'data-testid', 'data-aura-class'];
                        for (const attr of dataAttrs) {
                            const value = element.getAttribute(attr);
                            if (value) {
                                const selector = '[' + attr + '="' + value + '"]';
                                try {
                                    if (document.querySelectorAll(selector).length === 1) {
                                        return selector;
                                    }
                                } catch (e) {}
                            }
                        }
                        
                        // Try name attribute
                        if (element.name) {
                            return '[name="' + element.name + '"]';
                        }
                        
                        // Try aria-label (good for accessibility)
                        const ariaLabel = element.getAttribute('aria-label');
                        if (ariaLabel && ariaLabel.length > 0) {
                            return '[aria-label="' + ariaLabel + '"]';
                        }
                        
                        // Try specific class combinations
                        const classes = element.className.split(' ').filter(cls => cls && cls.length > 2);
                        if (classes.length > 0) {
                            // Try single unique classes first
                            for (const cls of classes) {
                                const selector = '.' + cls;
                                try {
                                    if (document.querySelectorAll(selector).length === 1) {
                                        return selector;
                                    }
                                } catch (e) {}
                            }
                            
                            // Try class combinations
                            if (classes.length >= 2) {
                                const selector = '.' + classes.slice(0, 2).join('.');
                                try {
                                    if (document.querySelectorAll(selector).length <= 3) {
                                        return selector;
                                    }
                                } catch (e) {}
                            }
                        }
                        
                        // Last resort: nth-of-type
                        const tagName = element.tagName.toLowerCase();
                        const siblings = Array.from(document.querySelectorAll(tagName));
                        const elementIndex = siblings.indexOf(element) + 1;
                        return tagName + ':nth-of-type(' + elementIndex + ')';
                    };
                    
                    // Process all clickable elements with enhanced information
                    const clickableElements = allClickables.slice(0, 30).map((el, index) => {
                        const rect = el.getBoundingClientRect();
                        const computedStyle = getComputedStyle(el);
                        
                        return {
                            text: (el.textContent || '').trim().substring(0, 150),
                            type: el.type || '',
                            tag: el.tagName.toLowerCase(),
                            id: el.id || '',
                            className: el.className || '',
                            selector: generateSmartSelector(el, index),
                            visible: el.offsetParent !== null && !el.hidden && rect.width > 0 && rect.height > 0,
                            enabled: !el.disabled,
                            ariaLabel: el.getAttribute('aria-label') || '',
                            title: el.title || '',
                            href: el.href || '',
                            position: {
                                x: rect.x,
                                y: rect.y,
                                width: rect.width,
                                height: rect.height
                            },
                            isButton: el.tagName.toLowerCase() === 'button' || el.type === 'button' || el.role === 'button',
                            isLink: el.tagName.toLowerCase() === 'a' && el.href,
                            isInput: ['input', 'textarea', 'select'].includes(el.tagName.toLowerCase()),
                            hasClickHandler: !!(el.onclick || el.getAttribute('onclick')),
                            cursor: computedStyle.cursor
                        };
                    }).filter(el => el.visible && (el.text.length > 0 || el.ariaLabel.length > 0 || el.isButton || el.isLink));
                    
                    // Separate different types for easier AI processing
                    const buttons = clickableElements.filter(el => el.isButton);
                    const links = clickableElements.filter(el => el.isLink);
                    
                    // Enhanced search detection
                    const searchElements = Array.from(document.querySelectorAll('input')).filter(input => {
                        const placeholder = (input.placeholder || '').toLowerCase();
                        const name = (input.name || '').toLowerCase();
                        const ariaLabel = (input.getAttribute('aria-label') || '').toLowerCase();
                        const className = (input.className || '').toLowerCase();
                        
                        return placeholder.includes('search') || 
                               name.includes('search') || 
                               ariaLabel.includes('search') ||
                               className.includes('search') ||
                               input.type === 'search';
                    });
                    
                    // Get visible text content (first 1500 chars)
                    const textContent = (document.body.innerText || '').substring(0, 1500);
                    
                    return ({
                        allClickables: clickableElements,
                        buttons: buttons,
                        links: links,
                        inputs: [],
                        searchElements: searchElements,
                        navigation: [],
                        textContent: textContent,
                        hasSearchBox: searchElements.length > 0,
                        pageType: document.title.toLowerCase().includes('google') ? 'google' : 'other',
                        totalClickableCount: clickableElements.length
                    });
                }
            """)
            except Exception as js_error:
                print(f"⚠️ JavaScript evaluation error: {js_error}")
                page_info = {
                    "searchElements": [],
                    "buttons": [],
                    "links": [],
                    "allClickables": [],
                    "textContent": f"JavaScript error: {js_error}"
                }
            
            return {
                "url": url,
                "title": title,
                "dom_info": page_info
            }
            
        except Exception as e:
            print(f"⚠️ Error getting page info: {e}")
            return {
                "url": self.page.url if self.page else "unknown",
                "title": "Error getting page info",
                "dom_info": {
                    "searchElements": [],
                    "buttons": [],
                    "links": [],
                    "allClickables": [],
                    "textContent": f"Error: {e}"
                }
            }
    
    async def handle_intelligent_click(self, action):
        """AI-driven intelligent click with support for numbered elements and natural language"""
        try:
            instruction = action.get('instruction', '')
            if not instruction:
                return {"success": False, "error": "No instruction provided for intelligent click"}
            
            instruction_lower = instruction.lower()
            
            # Check if user is referencing a numbered element from visual overlay
            import re
            number_match = re.search(r'(?:element\s+)?(?:number\s+)?(\d+)', instruction_lower)
            if number_match:
                element_number = int(number_match.group(1))
                
                # Try to click the numbered element directly
                click_js = f"""
                (function() {{
                    const overlays = document.querySelectorAll('.ai-clickable-overlay');
                    const targetOverlay = Array.from(overlays).find(overlay => {{
                        const label = overlay.querySelector('div');
                        return label && label.textContent === '{element_number}';
                    }});
                    
                    if (targetOverlay) {{
                        const rect = targetOverlay.getBoundingClientRect();
                        const scrollX = window.pageXOffset || document.documentElement.scrollLeft;
                        const scrollY = window.pageYOffset || document.documentElement.scrollTop;
                        
                        // Find the actual element at that position
                        const actualX = rect.left + scrollX + rect.width / 2;
                        const actualY = rect.top + scrollY + rect.height / 2;
                        
                        const targetElement = document.elementFromPoint(rect.left + rect.width / 2, rect.top + rect.height / 2);
                        
                        if (targetElement) {{
                            // Try different click methods
                            try {{
                                targetElement.click();
                                return ({{ success: true, message: 'Clicked element number {element_number}' }});
                            }} catch (e) {{
                                // Fallback: dispatch click event
                                targetElement.dispatchEvent(new MouseEvent('click', {{
                                    bubbles: true,
                                    cancelable: true,
                                    view: window
                                }}));
                                return ({{ success: true, message: 'Clicked element number {element_number} (fallback)' }});
                            }}
                        }}
                    }}
                    
                    return ({{ success: false, error: 'Element number {element_number} not found' }});
                }})();
                """
                
                result = await self.page.evaluate(click_js)
                if result.get('success'):
                    return result
            
            # Fallback to semantic matching for natural language instructions
            page_info = await self.get_page_info()
            clickables = page_info.get('dom_info', {}).get('allClickables', [])
            
            if not clickables:
                return {"success": False, "error": "No clickable elements found on page"}
            
            # Enhanced AI-driven semantic matching
            best_match = self._find_best_clickable_match(clickables, instruction)
            if not best_match:
                return {"success": False, "error": f"No element found matching instruction: {instruction}"}
            
            # Execute the click using the best match
            click_action = {
                'type': 'click',
                'selector': best_match['selector'],
                'description': best_match['text'][:50] or best_match['tag']
            }
            
            click_result = await self.handle_click(click_action)
            
            # Add context about what was clicked
            if click_result.get('success'):
                element_desc = best_match['text'][:50] if best_match['text'] else f"<{best_match['tag']}>"
                click_result['message'] = f"Clicked: {element_desc}"
            
            return click_result
            
        except Exception as e:
            return {"success": False, "error": f"Intelligent click failed: {e}"}
    
    async def handle_scan_clickables(self, action):
        """AI-driven visual overlay system - shows numbered squares on all clickable elements"""
        try:
            # Enhanced visual overlay system with AI-driven element detection
            overlay_js = """
            // AI-Driven Visual Overlay System for Clickable Elements
            (function() {
                // Remove existing overlays first
                const existingOverlays = document.querySelectorAll('.ai-clickable-overlay');
                existingOverlays.forEach(overlay => overlay.remove());
                
                // Comprehensive AI-driven clickable detection
                const findAllClickableElements = () => {
                    const clickableSelectors = [
                        // Standard interactive elements
                        'button', 'a[href]', 'input[type="button"]', 'input[type="submit"]',
                        '[role="button"]', '[role="link"]', '[role="menuitem"]', '[role="tab"]',
                        
                        // Modern web app patterns
                        '[onclick]', '[data-click]', '[data-action]', '[data-target]',
                        '.btn', '.button', '.Button', '[class*="btn"]', '[class*="button"]',
                        
                        // Complex UI frameworks (Salesforce, React, etc.)
                        '.slds-button', '[data-aura-class*="Button"]', '.forceActionLink',
                        '.uiButton', '[data-recordid]', '[data-navigation]',
                        
                        // Interactive elements with specific behaviors
                        '[tabindex="0"]', '[tabindex="-1"]', 'li[role="option"]',
                        'div[role="button"]', 'span[role="button"]', '[aria-expanded]',
                        
                        // Elements that look clickable
                        '[style*="cursor: pointer"]', '[style*="cursor:pointer"]'
                    ];
                    
                    const allElements = new Set();
                    
                    // Collect elements by selectors
                    clickableSelectors.forEach(selector => {
                        try {
                            document.querySelectorAll(selector).forEach(el => allElements.add(el));
                        } catch (e) {
                            // Skip invalid selectors
                        }
                    });
                    
                    // AI-driven additional detection
                    const potentialElements = Array.from(document.querySelectorAll('*'));
                    potentialElements.forEach(el => {
                        if (allElements.has(el)) return;
                        
                        // Check computed style for cursor pointer
                        const style = getComputedStyle(el);
                        if (style.cursor === 'pointer') {
                            allElements.add(el);
                        }
                        
                        // Check for event listeners (AI heuristic)
                        if (el.onclick || el.getAttribute('onclick')) {
                            allElements.add(el);
                        }
                        
                        // Check text content for action words (AI pattern recognition)
                        const text = el.textContent?.trim().toLowerCase() || '';
                        const actionWords = ['click', 'submit', 'save', 'cancel', 'continue', 'next', 'back', 'view', 'edit', 'delete', 'add', 'create', 'update', 'go', 'search'];
                        if (text.length > 0 && text.length < 100 && actionWords.some(word => text.includes(word))) {
                            const rect = el.getBoundingClientRect();
                            if (rect.width > 20 && rect.height > 20) {
                                allElements.add(el);
                            }
                        }
                    });
                    
                    // Filter for visible and interactive elements
                    return Array.from(allElements).filter(el => {
                        const rect = el.getBoundingClientRect();
                        const style = getComputedStyle(el);
                        
                        // Must be visible and have reasonable size
                        const isVisible = rect.width > 0 && rect.height > 0 && 
                                        style.display !== 'none' && 
                                        style.visibility !== 'hidden' && 
                                        el.offsetParent !== null;
                        
                        // Must be enabled (if applicable)
                        const isEnabled = !el.disabled;
                        
                        // Must be in viewport or nearby
                        const isInViewport = rect.top >= -100 && rect.top <= window.innerHeight + 100 &&
                                           rect.left >= -100 && rect.left <= window.innerWidth + 100;
                        
                        return isVisible && isEnabled && isInViewport;
                    });
                };
                
                // Get all clickable elements using AI detection
                const clickableElements = findAllClickableElements();
                
                // Create visual overlays for each element
                const overlays = [];
                clickableElements.forEach((element, index) => {
                    const rect = element.getBoundingClientRect();
                    const scrollX = window.pageXOffset || document.documentElement.scrollLeft;
                    const scrollY = window.pageYOffset || document.documentElement.scrollTop;
                    
                    // Create overlay container
                    const overlay = document.createElement('div');
                    overlay.className = 'ai-clickable-overlay';
                    overlay.style.cssText = 
                        'position: absolute;' +
                        'left: ' + (rect.left + scrollX) + 'px;' +
                        'top: ' + (rect.top + scrollY) + 'px;' +
                        'width: ' + rect.width + 'px;' +
                        'height: ' + rect.height + 'px;' +
                        'border: 2px solid #FF6B6B;' +
                        'background: rgba(255, 107, 107, 0.1);' +
                        'z-index: 999999;' +
                        'pointer-events: none;' +
                        'box-sizing: border-box;' +
                        'border-radius: 4px;' +
                        'animation: aiPulse 2s infinite;';
                    
                    // Create number label
                    const label = document.createElement('div');
                    label.style.cssText = 
                        'position: absolute;' +
                        'top: -8px;' +
                        'left: -8px;' +
                        'width: 24px;' +
                        'height: 24px;' +
                        'background: #FF6B6B;' +
                        'color: white;' +
                        'border-radius: 50%;' +
                        'display: flex;' +
                        'align-items: center;' +
                        'justify-content: center;' +
                        'font-family: Arial, sans-serif;' +
                        'font-size: 12px;' +
                        'font-weight: bold;' +
                        'box-shadow: 0 2px 4px rgba(0,0,0,0.3);';
                    label.textContent = (index + 1).toString();
                    
                    // Create info tooltip
                    const tooltip = document.createElement('div');
                    const elementText = element.textContent?.trim().substring(0, 50) || 
                                      element.getAttribute('aria-label') || 
                                      element.getAttribute('title') || 
                                      element.tagName.toLowerCase();
                    
                    tooltip.style.cssText = 
                        'position: absolute;' +
                        'bottom: 100%;' +
                        'left: 50%;' +
                        'transform: translateX(-50%);' +
                        'background: rgba(0, 0, 0, 0.8);' +
                        'color: white;' +
                        'padding: 4px 8px;' +
                        'border-radius: 4px;' +
                        'font-size: 11px;' +
                        'white-space: nowrap;' +
                        'max-width: 200px;' +
                        'overflow: hidden;' +
                        'text-overflow: ellipsis;' +
                        'opacity: 0;' +
                        'transition: opacity 0.3s;' +
                        'font-family: Arial, sans-serif;';
                    tooltip.textContent = (index + 1) + ': ' + elementText;
                    
                    // Show tooltip on hover
                    overlay.addEventListener('mouseenter', () => {
                        tooltip.style.opacity = '1';
                    });
                    overlay.addEventListener('mouseleave', () => {
                        tooltip.style.opacity = '0';
                    });
                    
                    overlay.appendChild(label);
                    overlay.appendChild(tooltip);
                    document.body.appendChild(overlay);
                    
                    overlays.push({
                        overlay,
                        element,
                        index: index + 1,
                        text: elementText,
                        selector: generateSmartSelector(element)
                    });
                });
                
                // Add CSS animation
                if (!document.querySelector('#ai-overlay-styles')) {
                    const style = document.createElement('style');
                    style.id = 'ai-overlay-styles';
                    style.textContent = `
                        @keyframes aiPulse {
                            0%, 100% { border-color: #FF6B6B; background: rgba(255, 107, 107, 0.1); }
                            50% { border-color: #4ECDC4; background: rgba(78, 205, 196, 0.15); }
                        }
                        .ai-clickable-overlay:hover {
                            border-color: #4ECDC4 !important;
                            background: rgba(78, 205, 196, 0.2) !important;
                        }
                    `;
                    document.head.appendChild(style);
                }
                
                // Generate smart selector function (reused from page analysis)
                function generateSmartSelector(element) {
                    if (element.id) return '#' + element.id;
                    if (element.name) return '[name="' + element.name + '"]';
                    
                    const ariaLabel = element.getAttribute('aria-label');
                    if (ariaLabel) return '[aria-label="' + ariaLabel + '"]';
                    
                    const text = (element.textContent || '').trim();
                    if (text && text.length < 50) {
                        return element.tagName.toLowerCase() + ':has-text("' + text + '")';
                    }
                    
                    return element.tagName.toLowerCase() + ':nth-of-type(' + (Array.from(element.parentNode.children).indexOf(element) + 1) + ')';
                }
                
                // Return results for the agent
                return {
                    success: true,
                    message: 'AI detected and highlighted ' + overlays.length + ' clickable elements',
                    elements: overlays.map(o => ({
                        index: o.index,
                        text: o.text,
                        selector: o.selector,
                        tag: o.element.tagName.toLowerCase()
                    }))
                };
            })();
            """
            
            result = await self.page.evaluate(overlay_js)
            
            if result.get('success'):
                # Enhanced logging for user visibility
                elements = result.get('elements', [])
                print(f"\n🎯 AI Visual Overlay System Activated!")
                print(f"📊 Detected {len(elements)} clickable elements:")
                
                for elem in elements[:15]:  # Show first 15
                    index = elem['index']
                    text = elem['text'][:40] if elem['text'] else f"<{elem['tag']}>"
                    print(f"   [{index:2d}] {text}")
                
                if len(elements) > 15:
                    print(f"   ... and {len(elements) - 15} more elements")
                
                print(f"\n💡 Use 'intelligent_click' with instructions like:")
                print(f"   - 'click element number 5'")
                print(f"   - 'click the search button'")
                print(f"   - 'click leads button'")
                
                return {
                    "success": True,
                    "message": f"Visual overlay activated - {len(elements)} elements highlighted",
                    "elements_found": len(elements),
                    "elements": elements
                }
            else:
                return {"success": False, "error": "Failed to create visual overlays"}
                
        except Exception as e:
            return {"success": False, "error": f"Visual overlay failed: {e}"}
