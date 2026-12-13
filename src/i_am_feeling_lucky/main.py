import os
import random
from i_am_feeling_lucky import question
from i_am_feeling_lucky import rockpaperscissors


def main():
    if not passed_question():
        print('Unlucky.')
        exit(0)

    print('You truly are lucky.')

def find_random_file(current_dir: str) -> str | None:
    try:
        items = os.listdir(current_dir)
    except (PermissionError, FileNotFoundError):
        return None

    ignored_dirs = {'proc', 'sys', 'dev', 'boot', 'efi', 'Volumes', '.file'} if os.name != 'nt' else {'$Recycle.Bin', 'System Volume Information'}

    files = []
    dirs = []

    for item in items:
        full_path = os.path.join(current_dir, item)
        if current_dir in ("/", "C:\\") and item in ignored_dirs:
            continue
        try:
            if os.path.isfile(full_path):
                files.append(full_path)
            elif os.path.isdir(full_path):
                dirs.append(full_path)
        except (PermissionError, FileNotFoundError):
            continue

    if files and dirs:
        if random.choice([True, False]):
            return random.choice(files)
        else:
            random.shuffle(dirs)
            for sub_dir in dirs:
                found_file = find_random_file(sub_dir)
                if found_file:
                    return found_file
            return random.choice(files)

    if files:
        return random.choice(files)

    if dirs:
        random.shuffle(dirs)
        for sub_dir in dirs:
            found_file = find_random_file(sub_dir)
            if found_file:
                return found_file

    return None

def passed_question() -> bool:
    match random.randint(0,2):
        case 0:
            return rockpaperscissors.game()
        case 1:
            a = random.randint(0,100)
            b = random.randint(0,100)
            return int(input(f'What is {a} + {b}? :')) == a+b
        case 2:
            return question.question()
        case _:
            return True

def should_actually_delete() -> bool:
        #return True
        return False

if __name__ == '__main__':
    main()
