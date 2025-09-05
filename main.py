#!/usr/bin/env python3
"""
AI-Driven Browser Agent
A fully flexible, AI-powered browser automation agent that can handle any goal
without hardcoded website restrictions.
"""

import asyncio
import sys
from agent.browser_agent import AIDrivenBrowserAgent

def print_banner():
    """Print the application banner"""
    print("="*60)
    print("🤖 AI-DRIVEN BROWSER AGENT")
    print("="*60)
    print("🚀 Fully flexible, AI-powered browser automation")
    print("🌐 No website restrictions - AI determines the best approach")
    print("🧠 Intelligent planning and adaptive execution")
    print("💡 Just describe your goal and let AI figure out how to achieve it!")
    print("="*60)

async def main():
    """Main application entry point"""
    print_banner()
    
    # Initialize the AI-driven browser agent
    agent = AIDrivenBrowserAgent()
    
    try:
        while True:
            print("\n" + "─"*50)
            print("💭 What would you like me to do?")
            print("   • Type 'quit' to exit")
            print("─"*50)
            
            # Get user input
            goal = input("\n🎯 Your goal: ").strip()
            
            # Check for exit command
            if goal.lower() in ['quit', 'exit', 'q']:
                print("\n👋 Thanks for using AI-Driven Browser Agent!")
                break
            
            # Validate input
            if not goal:
                print("⚠️ Please enter a goal!")
                continue
            
            print(f"\n🚀 Starting AI-driven execution for: '{goal}'")
            print("🔄 The AI will determine the best websites and approach...")
            
            # Execute the goal using AI-driven planning
            try:
                result = await agent.execute_goal(goal)
                
                # Display results
                if result.get('success'):
                    print(f"\n✅ {result.get('message', 'Goal execution completed')}")
                else:
                    print(f"\n❌ {result.get('error', 'Goal execution failed')}")
                
                # Show task summary
                summary = agent.get_task_summary()
                if summary != "No task executed":
                    print(f"\n📊 Task Summary:")
                    print(f"   Goal: {summary['goal']}")
                    print(f"   Status: {summary['status']}")
                    print(f"   Steps: {summary['steps_completed']}")
                
            except KeyboardInterrupt:
                print("\n⏹️ Execution interrupted by user")
            except Exception as e:
                print(f"\n💥 Unexpected error: {e}")
            
            # Ask if user wants to continue
            print("\n" + "─"*30)
            continue_choice = input("🔄 Would you like to try another goal? (y/n): ").strip().lower()
            if continue_choice not in ['y', 'yes', '']:
                print("\n👋 Thanks for using AI-Driven Browser Agent!")
                break
    
    except KeyboardInterrupt:
        print("\n\n👋 Goodbye!")
    except Exception as e:
        print(f"\n💥 Application error: {e}")
    finally:
        # Cleanup browser when application exits
        try:
            if agent and agent.executor:
                await agent.executor.cleanup()
                print("🧹 Browser cleanup completed")
        except:
            pass

if __name__ == "__main__":
    print("🔧 Initializing AI-Driven Browser Agent...")
    
    # Run the main application
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n\n👋 Application terminated by user")
    except Exception as e:
        print(f"\n💥 Fatal error: {e}")
        sys.exit(1)
