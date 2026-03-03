from ollama import web_search as ollama_web_search
from ollama import web_fetch as ollama_web_fetch
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("todo-mcp")

@mcp.tool()
def web_search(query: str):
    """web検索を行う

    Args:
      query: 検索対象文字列
    """
    return ollama_web_search(query).model_dump_json()


@mcp.tool()
def web_fetch(url: str):
    """webページの取得

    Args:
      url: URL
    """
    return ollama_web_fetch(query).model_dump_json()



def main():
    mcp.run()


if __name__ == "__main__":
    main()
