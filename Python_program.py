from openai import OpenAI

client = OpenAI(
    api_key="sk-c1h90wgQ3WJJsI_KK8bOaw",
    base_url="https://llmgw-wp.tekstac.com"
)

response = client.chat.completions.create(
    model="global.anthropic.claude-haiku-4-5-20251001-v1:0",
    messages=[
        {
            "role": "user",
            "content": "create a regex to capture dynamic value Xf34-df2aA from jmeter response as Location:  https:/kk4-mm.com/&state=Xf34-df2aA&nonce="
            }
    ],
    temperature=0.7
)

print(response.choices[0].message.content)