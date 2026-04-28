import os

HIGHSCORE_FILE = 'highscore.txt'

def load_highscore():
    try:
        if os.path.exists(HIGHSCORE_FILE):
            with open(HIGHSCORE_FILE, 'r') as f:
                return int(f.read())
    except:
        pass
    return 0

def save_highscore(hs):
    try:
        with open(HIGHSCORE_FILE, 'w') as f:
            f.write(str(hs))
    except Exception as e:
        print(f"Error saving highscore: {e}")
