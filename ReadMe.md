Command to run the application:
    python -m venv .venv

    For mac or linux:
    source .venv/bin/activate

    For windows:


    python -m src.main   

    


For developer mode:
    .venv/bin/watchmedo auto-restart \                       
    --patterns="*.py" \
    --recursive \
    --ignore-patterns="*/__pycache__/*" \
    --debounce-interval=1 \
    -- .venv/bin/python -m src.main 

