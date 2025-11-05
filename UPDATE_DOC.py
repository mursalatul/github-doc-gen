import os
import re
from pathlib import Path
from UPDATE_DOC_DATA import content, git_info


class CreateDocumentation:
    def writedoc(self, folder_file: list):
        # writing the data to DOCUMENTATION.md
        with open("DOCUMENTATION.md", "w") as doc:
            doc.write(f"# {content['title']}\n{content['text']}\n\n")

            doc.write(f"## {content['sub_title']}\n")

            # sorting the folders before adding to doc
            folder_file = sorted(folder_file)

            # writing folder/file entries
            for item in folder_file:
                doc.write(f"- [{item}]({content['path']}tree/{git_info['root_branch']}/{self.manage_space(item)})\n")

    def manage_space(self, file_name):
        # replace spaces with %20 for GitHub links
        return file_name.strip().replace(" ", "%20")


class Files:
    def get_all_valid_folder_files_dict(self):
        all_files = []
        # getting repository location
        cwd = os.getcwd()
        for f in os.listdir(cwd):
            # check if the file/dir is in ignore section or not.
            if f not in content['ignore']:
                # append if it is a file and show_file=True
                if content.get('show_file', True) and os.path.isfile(f):
                    all_files.append(f)
                # append if it is a folder and show_folder=True
                elif content.get('show_folder', True) and os.path.isdir(f):
                    all_files.append(f)
        return all_files


def check_yml():
    """Ensure the workflow file contains the branch from `git_info['root_branch']`.

    Safer approach than editing a fixed line index:
    - If `.github/workflows/run_update_doc_script.yml` is missing, warn and skip.
    - Find the `branches:` section and replace the first `- <branch>` entry under it.
    - Fallback: replace the first `- ` entry in the top of the file.
    """
    path = '.github/workflows/run_update_doc_script.yml'
    if not os.path.isfile(path):
        print(f"Warning: workflow file '{path}' not found — skipping branch sync.")
        return

    try:
        with open(path, 'r') as yml:
            lines = yml.readlines()
    except Exception as e:
        print(f"Error reading '{path}': {e}")
        return

    # try to locate the 'branches:' section
    branches_idx = None
    for i, line in enumerate(lines):
        if line.strip().startswith('branches:'):
            branches_idx = i
            break

    replaced = False

    if branches_idx is not None:
        # look for the first '- ' item after branches:
        for j in range(branches_idx + 1, min(branches_idx + 20, len(lines))):
            if lines[j].lstrip().startswith('- '):
                indent = lines[j][:len(lines[j]) - len(lines[j].lstrip())]
                desired_branch_line = f"{indent}- {git_info['root_branch']}\n"
                if lines[j].strip() != f"- {git_info['root_branch']}":
                    lines[j] = desired_branch_line
                    replaced = True
                break

    if branches_idx is None:
        # fallback: replace first '- ' entry in the first 20 lines
        for i, line in enumerate(lines[:20]):
            if line.lstrip().startswith('- '):
                indent = line[:len(line) - len(line.lstrip())]
                desired_branch_line = f"{indent}- {git_info['root_branch']}\n"
                if lines[i].strip() != f"- {git_info['root_branch']}":
                    lines[i] = desired_branch_line
                    replaced = True
                break

    if replaced:
        try:
            with open(path, 'w') as yml:
                yml.writelines(lines)
            print(f"Updated branch in '{path}' to '{git_info['root_branch']}'")
        except Exception as e:
            print(f"Error writing '{path}': {e}")
    else:
        print(f"No branch change needed in '{path}'")


def main():
    # ensure workflow branch matches config
    check_yml()
    # getting file data
    ff = Files()
    data = ff.get_all_valid_folder_files_dict()

    # writing to DOCUMENTATION.md
    doc = CreateDocumentation()
    doc.writedoc(data)


if __name__ == '__main__':
    main()
import os
import re
from UPDATE_DOC_DATA import content, git_info

class CreateDocumentation:
    def writedoc(self, folder_file: list):
        # writing the datas to doc
        with open("DOCUMENTATION.md", "w") as doc:
            doc.write(f"# {content['title']}\n{content['text']}\n\n")

            doc.write(f"## {content['sub_title']}\n")

            # sorting the folders before adding to doc
            folder_file = sorted(folder_file)

            # getting folder name and file list
            for files in folder_file:
                # writing folder name to doc
                doc.write(f"- [{files}]({content['path']}tree/{git_info['root_branch']}/{self.manage_space(files)})\n")

    def manage_space(self, file_name):
        # if there is any space in file name it will replace it by %20 as this is supported by github
        return file_name.strip().replace(" ", "%20")



class Files:
    def get_all_valid_folder_files_dict(self):
        all_files = []
        # getting repository location
        cwd = os.getcwd()
        for f in os.listdir(cwd):
            # check if the file/dir is in ignore section or not.
            # ignore files wont be counted
            if f not in content['ignore']:
                # append if it is a file and show_file=True
                if content['show_file'] and os.path.isfile(f):
                    all_files.append(f)
                # append if it is a folder and show_folder=True
                elif content['show_folder'] and os.path.isdir(f):
                    all_files.append(f)
        # return (all_files)
        return all_files

# indipendent function
def check_yml():
    # check if in the yml file, selected branch is the provided branch in UPDATE_DOC_DATA.py or not
    yml_path = Path('.github/workflows/run_update_doc_script.yml')
    if not yml_path.exists():
        # don't raise — warn and continue; caller can decide what to do
        print('Warning: workflow file not found: .github/workflows/run_update_doc_script.yml')
        return

    text = yml_path.read_text()
    lines = text.splitlines(keepends=True)

    # Find the 'branches:' line
    branches_idx = None
    for i, line in enumerate(lines):
        if line.strip().startswith('branches:'):
            branches_idx = i
            break

    if branches_idx is None:
        print("Warning: 'branches:' not found in workflow, skipping branch sync.")
        return

    # Find first '- ' entry after branches_idx and replace it; otherwise insert one
    replaced = False
    for j in range(branches_idx + 1, len(lines)):
        # stop if we hit a top-level key (no indent)
        if re.match(r'^\S', lines[j]):
            break
        if re.match(r'^\s*-\s*', lines[j]):
            indent_match = re.match(r'^(\s*)-', lines[j])
            indent = indent_match.group(1) if indent_match else '      '
            lines[j] = f"{indent}- {git_info['root_branch']}\n"
            replaced = True
            break

    if not replaced:
        # insert after branches line with a reasonable indent (6 spaces to match examples)
        insert_at = branches_idx + 1
        lines.insert(insert_at, f"      - {git_info['root_branch']}\n")

    yml_path.write_text(''.join(lines))


def main():
    # check if run_update_doc_script.yml has the currect root branch name or not
    check_yml()
    # getting file data
    ff = Files()
    data = ff.get_all_valid_folder_files_dict()

    # writing to Documentation.md
    doc = CreateDocumentation()
    doc.writedoc(data) # documentation will be written in the repo home


if __name__ == '__main__':
    main()
