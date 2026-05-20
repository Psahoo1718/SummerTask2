import os
from script2b import map_arena

# ==========================================
# MAIN DRIVER FILE FOR TASK 2B
# ==========================================

def main():
    print("Running Task 2B Bird's-Eye Navigator...\n")
    
    # Run student solution
    try:
        result = map_arena()
    except Exception as e:
        print(f"Error executing script: {e}")
        return

    # Print formatted output
    print("========== DETECTED OUTPUT ==========\n")

    if not result:
        print("No output returned.")
    else:
        for key, value in result.items():
            print(f"{key} : {value}")

    print("\n=====================================\n")

if __name__ == "__main__":
    main()