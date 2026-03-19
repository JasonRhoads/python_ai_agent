import argparse
import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from call_function import available_functions, call_function 

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

model_name = 'gemini-2.5-flash'
    # call the model, handle responses, etc.
parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()
# Now we can access `args.user_prompt`
messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

for _ in range(20):
    response = client.models.generate_content(
        model=model_name,
        contents=messages,
        config=types.GenerateContentConfig(
            system_instruction=system_prompt,
            tools=[available_functions],
            temperature=0
            ),
    )

    if response.candidates:
        for candidate in response.candidates:
            messages.append(candidate.content)


    if response.usage_metadata.candidates_token_count == None:
        raise RuntimeError("There was no response, this could be a failed API request")


    
        
    # After getting the response...
    if response.function_calls:
        parts = []
        for function_call in response.function_calls:
            function_call_result = call_function(function_call, args.verbose)
            if function_call_result.parts:
                if function_call_result.parts[0].function_response:
                    if function_call_result.parts[0].function_response.response:
                        parts.append(function_call_result.parts[0])
                        if args.verbose:    
                            print(f"-> {function_call_result.parts[0].function_response.response}")
                    else:
                        raise Exception
                else:
                    raise Exception
            else:
                raise Exception


        messages.append(types.Content(role="user", parts=parts))
    else:
        print("Final response:")
        print(response.text)
        break

else:
    print("Max iterations reached without a final response.")
    sys.exit(1)