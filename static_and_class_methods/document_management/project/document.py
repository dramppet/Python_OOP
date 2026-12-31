from typing import List

from static_and_class_methods.document_management.project.category import Category
from static_and_class_methods.document_management.project.topic import Topic


class Document:
    def __init__(self, id_document: int, category_id: int, topic_id: int, file_name: str):
        self.id = id_document
        self.category_id = category_id
        self.topic_id = topic_id
        self.file_name = file_name
        self.tags: List[str] = []

    @classmethod
    def from_instances(cls, id_document: int, category: Category, topic: Topic, file_name: str):
        return cls(id_document, category.id, topic.id, file_name)

    def add_tags(self, tag_content: str) -> str:
        if tag_content not in self.tags:
            self.tags.append(tag_content)
        else:
            return f'{tag_content} already in tags'

    def remove_tag(self, tag_content: str) -> str:
        if tag_content in self.tags:
            self.tags.remove(tag_content)
        else:
            return f'{tag_content} not in tags'

    def edit(self, file_name: str):
        if file_name is not None:
            self.file_name = file_name

    def __repr__(self):
        return (f"Document {self.id}: {self.file_name};"
                f" category {self.category_id}, topic {self.topic_id}, tags: {', '.join(self.tags)}")