from base import generate_response

messages = [
    {"role": "system", "content": "You are a python developer that outputs only code according to the users instructions"},
]

prompts = [
    "write some code to swap values",
    "add comprehensive documentation including: Function description Parameter descriptions Return value description Example usage Edge cases",
    "test cases using Python's unittest framework. Tests should cover: Basic functionality, Edge cases, Error cases, Various input scenarios",
]

responses = []

for i, prompt in enumerate(prompts, start=1):
    messages.append({"role": "user", "content": prompt})
    response = generate_response(messages)
    messages.append({"role": "assistant", "content": response})
    responses.append(response)
    print(f"response {i}: {response}")