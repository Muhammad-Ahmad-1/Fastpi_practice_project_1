# FastAPI E-commerce Project

## Setup & Running

This project uses a virtual environment to manage dependencies. You cannot run `uvicorn` directly from the standard terminal without activating the environment first.

### Option 1: The Easy Way (Recommended)
We have created a script that handles everything for you.
1. Open your terminal in the `fastapi-ecommerce` folder.
2. Run the script:
   ```powershell
   .\run_server.bat
   ```

### Option 2: Manual Run
If you want to run it manually, you **MUST** execute these three commands in order:

1. **Activate the virtual environment**:
   ```powershell
   .\.venv\Scripts\activate
   ```
   *(You should see `(.venv)` appear on the left side of your command prompt)*

2. **Go to the app directory**:
   ```powershell
   cd app
   ```

3. **Start the server**:
   ```powershell
   uvicorn main:app --reload
   ```

## Troubleshooting
- If you see `'uvicorn' is not recognized`, it means you skipped step 1 (Activation).
