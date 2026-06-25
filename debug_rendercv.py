import sys
import os
import pathlib

# Add src to sys.path
sys.path.insert(0, str(pathlib.Path.cwd() / "src"))

# Mock ProgressPanel to print directly
class MockProgressPanel:
    def __enter__(self):
        return self
    def __exit__(self, exc_type, exc_value, traceback):
        pass
    def update_progress(self, **kwargs):
        print(f"PROGRESS: {kwargs}")
    def finish_progress(self):
        print("DONE")
    def print_user_error(self, e):
        print(f"USER ERROR: {e}")
    def print_validation_errors(self, e):
        print(f"VALIDATION ERRORS: {e}")

try:
    from rendercv.cli.render_command.run_rendercv import run_rendercv
    print("Import successful")
    
    # Use our mock to ensure we see the output
    # Redirect stdout and stderr to a file
    with open("debug_output.txt", "w") as f:
        sys.stdout = f
        sys.stderr = f
        try:
            progress = MockProgressPanel()
            run_rendercv(pathlib.Path("Shobit_Kumar_CV_Final.yaml"), progress)
        except Exception as e:
            print(f"CRITICAL ERROR in run_rendercv: {e}")
            import traceback
            traceback.print_exc()
        finally:
             # reset
             sys.stdout = sys.__stdout__
             sys.stderr = sys.__stderr__

except Exception as e:
    with open("debug_output.txt", "a") as f:
        f.write(f"CRITICAL ERROR during setup: {e}\n")
    import traceback
    traceback.print_exc()
