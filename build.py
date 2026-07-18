from pathlib import Path

template_path = Path("template.html")
sections_dir = Path("sections")
output_path = Path("cv.html")


experience_dir = sections_dir / "experience"
experience = (experience_dir / "section.html").read_text()
job_items = "\n\n".join(
    path.read_text() for path in sorted(experience_dir.glob("[0-9]*.html"))
)
experience = experience.replace("<!-- JOBS -->", job_items)

projects_dir = sections_dir / "projects"
projects = (projects_dir / "section.html").read_text()
project_items = "\n\n".join(
    path.read_text() for path in sorted(projects_dir.glob("[0-9]*.html"))
)
projects = projects.replace("<!-- PROJECTS -->", project_items)


template = template_path.read_text()
template = template.replace("{{ experience }}", experience)
template = template.replace("{{ projects }}", projects)

for section_path in sections_dir.glob("*.html"):
    placeholder = f"{{{{ {section_path.stem} }}}}"
    content = section_path.read_text()

    if placeholder not in template:
        raise ValueError(f"Missing placeholder {placeholder} for {section_path}")

    template = template.replace(placeholder, content)

output_path.write_text(template)
