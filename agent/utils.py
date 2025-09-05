async def extract_dom_info(page):
    try:
        # Extract key information from the page
        info = await page.evaluate("""
            () => {
                const inputs = Array.from(document.querySelectorAll('input, textarea, select')).map(el => ({
                    type: el.type || el.tagName.toLowerCase(),
                    name: el.name,
                    id: el.id,
                    placeholder: el.placeholder,
                    value: el.value,
                    label: el.labels && el.labels[0] ? el.labels[0].textContent.trim() : '',
                    ariaLabel: el.getAttribute('aria-label'),
                    required: el.required,
                    disabled: el.disabled,
                    readonly: el.readOnly,
                    checked: el.checked,
                    multiple: el.multiple,
                    options: el.tagName.toLowerCase() === 'select' ? Array.from(el.options).map(opt => opt.text) : null,
                    selector: el.tagName.toLowerCase() + 
                             (el.id ? '#' + el.id : '') + 
                             (el.name ? '[name="' + el.name + '"]' : '') +
                             (el.className ? '.' + el.className.split(' ').join('.') : '')
                })).slice(0, 15);
                
                const buttons = Array.from(document.querySelectorAll('button, input[type="submit"], input[type="button"], [role="button"]')).map(el => ({
                    text: el.textContent.trim() || el.value || 'Button',
                    type: el.type,
                    selector: el.tagName.toLowerCase() + (el.id ? '#' + el.id : '') + (el.className ? '.' + el.className.split(' ').join('.') : '')
                })).slice(0, 8);
                
                const links = Array.from(document.querySelectorAll('a')).map(el => ({
                    text: el.textContent.trim(),
                    href: el.href,
                    selector: 'a[href="' + el.getAttribute('href') + '"]'
                })).slice(0, 5);
                
                return {
                    inputs: inputs,
                    buttons: buttons,
                    links: links,
                    hasSearchBox: !!document.querySelector('input[type="search"], input[name="q"], input[name="search_query"], input[placeholder*="search" i]'),
                    hasLoginForm: !!document.querySelector('input[type="password"], input[name="password"], input[placeholder*="password" i]'),
                    hasSignupForm: !!document.querySelector('input[name*="email"], input[type="email"], input[placeholder*="email" i]'),
                    hasFileUpload: !!document.querySelector('input[type="file"]'),
                    hasCheckboxes: !!document.querySelector('input[type="checkbox"]'),
                    hasRadioButtons: !!document.querySelector('input[type="radio"]'),
                    hasDropdowns: !!document.querySelector('select'),
                    hasColorPicker: !!document.querySelector('input[type="color"]'),
                    hasDatePicker: !!document.querySelector('input[type="date"]'),
                    hasRangeSlider: !!document.querySelector('input[type="range"]')
                };
            }
        """)
        
        return format_dom_info(info)
    except Exception as e:
        return f"Error extracting DOM: {str(e)}"

def format_dom_info(info):
    result = []
    
    # Form type indicators
    form_types = []
    if info.get('hasSearchBox'):
        form_types.append("Search box")
    if info.get('hasLoginForm'):
        form_types.append("Login form")
    if info.get('hasSignupForm'):
        form_types.append("Signup form")
    if info.get('hasFileUpload'):
        form_types.append("File upload")
    if info.get('hasCheckboxes'):
        form_types.append("Checkboxes")
    if info.get('hasRadioButtons'):
        form_types.append("Radio buttons")
    if info.get('hasDropdowns'):
        form_types.append("Dropdowns")
    if info.get('hasColorPicker'):
        form_types.append("Color picker")
    if info.get('hasDatePicker'):
        form_types.append("Date picker")
    if info.get('hasRangeSlider'):
        form_types.append("Range slider")
    
    if form_types:
        result.append(f"✓ Found: {', '.join(form_types)}")
    
    if info.get('inputs'):
        result.append(f"\nForm Fields ({len(info['inputs'])} found):")
        for inp in info['inputs'][:8]:
            field_info = f"  - {inp['type']}"
            if inp.get('name'):
                field_info += f" (name: {inp['name']})"
            elif inp.get('id'):
                field_info += f" (id: {inp['id']})"
            
            if inp.get('placeholder'):
                field_info += f" placeholder: '{inp['placeholder']}'"
            if inp.get('label'):
                field_info += f" label: '{inp['label']}'"
            if inp.get('required'):
                field_info += " [REQUIRED]"
            if inp.get('disabled'):
                field_info += " [DISABLED]"
            if inp.get('readonly'):
                field_info += " [READONLY]"
            if inp.get('checked'):
                field_info += " [CHECKED]"
            
            # Show current value if any
            if inp.get('value') and inp['value'].strip():
                value = inp['value'][:20] + "..." if len(inp['value']) > 20 else inp['value']
                field_info += f" value: '{value}'"
            
            # Show select options
            if inp.get('options') and len(inp['options']) > 0:
                options = ', '.join(inp['options'][:3])
                if len(inp['options']) > 3:
                    options += f" +{len(inp['options'])-3} more"
                field_info += f" options: [{options}]"
            
            result.append(field_info)
    
    if info.get('buttons'):
        result.append(f"\nButtons ({len(info['buttons'])} found):")
        for btn in info['buttons'][:4]:
            text = btn['text'][:40] + "..." if len(btn['text']) > 40 else btn['text']
            btn_type = f" ({btn['type']})" if btn.get('type') else ""
            result.append(f"  - '{text}'{btn_type}")
    
    if info.get('links'):
        result.append(f"\nLinks ({len(info['links'])} found):")
        for link in info['links'][:3]:
            text = link['text'][:30] + "..." if len(link['text']) > 30 else link['text']
            result.append(f"  - '{text}'")
    
    return "\n".join(result)
