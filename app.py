!pip -q install google-genai gradio

from google import genai
import gradio as gr


client = genai.Client(api_key="")
def generate_blog(topic, audience, tone, words):

  prompt = f""
  Write a {Words}-Word blog.
  Topic: {topic}
  Audience: {audience}
  Tone: {tone}
  Include:
  -Tittle
  -Introduction
  -Key Points
  -Examples
  -Disadvantages
  -Conclusion
  ""
  response = client.models.generate_content
  (
  model="gemini-2.5-flash",
  contents=prompt
  )

  return response.textdemo = gr.Interface(
    fn=generate_blog,
    inputs=[
    gr.Textbox(label="Topic"),
    gr.Textbox(label="Audience"),
    gr.Dropdown(["Professional","Causal","Technical","Inspirational"],
    label="Tone"
    ),
    gr.Slider(200,1000,values=500,label="Word Count")
    ],
    outputs="markdown",
    title="AI Blog Generator (Gemini)"
)
demo.laumch()
