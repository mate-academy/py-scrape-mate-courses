from dataclasses import dataclass, fields
import requests
from bs4 import BeautifulSoup, Tag


BASE_URL = "https://mate.academy/"


@dataclass
class Course:
    name: str
    short_description: str
    duration: str


COURSE_FIELDS = [field.name for field in fields(Course)]


def parse_single_course(course: Tag) -> Course:
    return (Course(
        name=course.select_one(".FUm52q_title").text,
        short_description=course.select_one(".FUm52q_description").text,
        duration=course.select_one(".FUm52q_duration").text,
    ))


def get_all_courses() -> list[Course]:
    text = requests.get(BASE_URL).content
    page_soup = BeautifulSoup(text, "html.parser")

    courses = page_soup.select(".FUm52q_content")
    return [parse_single_course(course) for course in courses]
