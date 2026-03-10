import argparse
import os
import sys

from dotenv import load_dotenv

from call_function import available_functions, call_function
from prompts import system_prompt


def main():
    parser = argparse.ArgumentParser(description="AIgent")
    parser.add_argument("user_prompt", type=str, help="User LLM prompt")
    parser.add_argument(
        "--verbose", action="store_true", help="Turns on verbose output"
    )
    args = parser.parse_args()

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key == None:
        raise RuntimeError("The Gemini API key was not found")

    from google import genai
    from google.genai import types

    client = genai.Client(api_key=api_key)

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    for i in range(20):
        print(f"I've started iteration {i}")
        response = client.models.generate_content(
            model="gemini-2.5-flash-lite",
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[available_functions], system_instruction=system_prompt
            ),
        )
        print(f"Executing iteration {i}")

        # iterate through model candidates (responses) and add to the messages list for future call awareness
        if response.candidates:
            for candidate in response.candidates:
                messages.append(candidate.content)

        list_of_responses = []

        if response.usage_metadata is None:
            raise RuntimeError("No response received from the model API")
        elif args.verbose == True:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

        if response.function_calls is not None:
            for function_call in response.function_calls:
                # print(f"Calling function: {function_call.name}({function_call.args})")
                function_call_result = call_function(function_call)
                # print(response.text)
                if not function_call_result.parts:
                    raise Exception("function_call_result's parts is empty")
                if not function_call_result.parts[0].function_response:
                    raise Exception(
                        "function_call_result's parts.function_response is empty"
                    )
                if not function_call_result.parts[0].function_response.response:
                    raise Exception("the end response is empty")
                list_of_responses.append(function_call_result.parts[0])
                print(f"-> {function_call_result.parts[0].function_response.response}")

        else:
            print(response.text)
            sys.exit(0)

        messages.append(types.Content(role="user", parts=list_of_responses))

    sys.exit(1)


if __name__ == "__main__":
    main()
