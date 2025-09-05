import asyncio
from agent.task import Task
from agent.planner import Planner
from agent.executor import AIExecutor

class AIDrivenBrowserAgent:
    def __init__(self):
        self.task = None
        self.planner = Planner()
        self.executor = AIExecutor()
    
    async def execute_goal(self, goal):
        """
        Execute a goal with fully AI-driven planning and execution.
        No hardcoded website restrictions - AI determines everything.
        """
        print(f"🎯 Starting AI-driven goal execution: {goal}")
        
        # Initialize task and browser
        self.task = Task(goal)
        await self.executor.setup()
        
        try:
            # Main execution loop with AI-driven decisions
            max_steps = 20  # Allow more steps for complex goals
            
            for step in range(1, max_steps + 1):
                print(f"\n🔄 Step {step}/{max_steps}")
                
                # Get current page context for AI planning
                page_info = await self.executor.get_page_info()
                
                # Let AI plan the next action based on goal and context
                plan_result = await self.planner.plan_next_action(
                    goal, 
                    page_info.get('dom_info', {}), 
                    page_info.get('url', ''), 
                    self.task.history
                )
                
                # Validate plan result format
                if not isinstance(plan_result, dict):
                    print(f"⚠️ Invalid plan result format: {plan_result}")
                    plan_result = {"action": {"type": "done"}, "reasoning": "Invalid plan format"}
                
                action = plan_result['action']
                reasoning = plan_result.get('reasoning', 'AI-planned action')
                
                print(f"🧠 AI Reasoning: {reasoning}")
                print(f"⚡ Action: {action}")
                
                # Validate action format
                if not isinstance(action, dict):
                    print(f"⚠️ Invalid action format: {action}")
                    action = {"type": "done"}
                
                # Check if goal is completed
                if action.get('type') == 'done' or action.get('action') == 'done':
                    print("✅ Goal completed!")
                    break
                
                # Execute the AI-planned action
                try:
                    result = await self.executor.execute_action(action)
                    
                    # Log results
                    if result.get('success'):
                        print(f"✅ Success: {result.get('message', 'Action completed')}")
                    else:
                        print(f"❌ Failed: {result.get('error', 'Unknown error')}")
                    
                    # Add to task history for AI learning
                    self.task.add_step(action, result)
                    
                except Exception as exec_error:
                    print(f"💥 Execution error: {exec_error}")
                    import traceback
                    traceback.print_exc()
                    error_result = {"success": False, "error": str(exec_error)}
                    self.task.add_step(action, error_result)
                
                # Allow AI to continue planning even after failures
                # The AI will adapt its strategy based on the results
                
                # Small delay between actions
                await asyncio.sleep(1)
            
            if step >= max_steps:
                print(f"⏱️ Reached maximum steps ({max_steps}). Goal may not be fully completed.")
            
            return {"success": True, "message": f"AI-driven execution completed in {step} steps"}
        
        except Exception as e:
            print(f"💥 Execution failed: {e}")
            return {"success": False, "error": str(e)}
        
        finally:
            # Don't cleanup automatically - keep browser open for user interaction
            print("🔄 Task completed. Browser remains open for continued use.")
            print("💡 You can continue with another goal or type 'quit' to exit.")
    
    def get_task_summary(self):
        """Get summary of the executed task"""
        if not self.task:
            return "No task executed"
        
        return {
            "goal": self.task.goal,
            "status": self.task.status,
            "steps_completed": len(self.task.history),
            "history": self.task.history
        }
