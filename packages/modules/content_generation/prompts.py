from packages.core.llm import PromptTemplate


CONTENT_OUTLINE_PROMPT = PromptTemplate(
    name="content-outline",
    version="1.0.0",
    instructions=(
        "Create a concise and professional content outline. "
        "Follow the supplied response schema exactly. "
        "Do not include unsupported fields."
    ),
    user_template=(
        "Create a content outline for this request.\n\n"
        "Topic: {topic}\n"
        "Audience: {audience}\n"
        "Purpose: {purpose}"
    ),
)