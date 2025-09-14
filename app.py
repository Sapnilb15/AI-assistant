import sys 
sys.dont_write_bytecode = True
import gradio as gr
from rag import get_rag_response

# simple gradio interface to interact with the RAG model
# gradio allows to quickly build a browser based interface without react or html/css
iface = gr.Interface(
    fn=get_rag_response, # function to call for generating responses
    inputs=gr.Textbox(lines=2, placeholder="Enter your question here"),
    outputs="markdown", # using markdown for clean output
    title="LLM Assistant",
    description="Ask a question about your documents. The assistant will use a RAG model to find relevant information and generate an answer.",
    theme="soft" # play with the themes
)


if __name__ == "__main__":
    iface.launch()