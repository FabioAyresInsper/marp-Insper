import subprocess
from pathlib import Path
from typing import Callable


def process_lectures(
    lectures: dict[str, Callable[[str], str]],
    lectures_dir: Path,
    build_dir: Path,
) -> None:
    # Ensure build directory exists and is empty.
    build_dir.mkdir(parents=True, exist_ok=True)
    for path in build_dir.iterdir():
        if path.is_file():
            path.unlink()

    for lecture_filename, processor in lectures.items():
        # Read lecture content.
        lecture_path = lectures_dir / lecture_filename
        with lecture_path.open('r', encoding='utf8') as file:
            content = file.read()

        # Process lecture content.
        processed_content = processor(content)

        # Write processed content to build directory.
        output_path = build_dir / lecture_path.name
        with output_path.open('w', encoding='utf8') as file:
            file.write(processed_content)

    # Build pdfs using marp.
    for markdown_file_path in build_dir.glob('*.md'):
        try:
            subprocess.run(
                [
                    'marp',
                    '--pdf',
                    '--allow-local-files',
                    '--theme',
                    '../src/insper-theme.css',
                    str(markdown_file_path),
                ],
                check=True,
                capture_output=True,
                cwd=str(build_dir),
            )
        except subprocess.CalledProcessError as e:
            print(f'Error building {markdown_file_path.name}:')
            print(e.stdout.decode())
            print(e.stderr.decode())

    # Clean markdowns in build directory.
    for markdown_file_path in build_dir.glob('*.md'):
        markdown_file_path.unlink()


def process_example_lecture(content: str) -> str:
    content = content.replace('&aula', '1')
    content = content.replace('&proximo', 'Ha!')
    return content


def main() -> None:
    base_dir = Path(__file__).parents[1]
    build_dir = base_dir / 'build'
    lecture_dir = base_dir / 'example'
    print(f'Building lectures from {lecture_dir} into {build_dir}...')

    example_lecture = 'Aula.md'

    lectures = {
        example_lecture: process_example_lecture,
    }
    process_lectures(lectures, lecture_dir, build_dir)


if __name__ == '__main__':
    main()
