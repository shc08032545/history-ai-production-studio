import os
import sys
import asyncio
from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import (
    Tool,
    TextContent,
)
from mcp_sub_server.dead_air_aligner import DeadAirAwareAligner

# Create MCP Server instance
app = Server("thai-sub-aligner-mcp")
_aligner = None

def get_aligner():
    global _aligner
    if _aligner is None:
        _aligner = DeadAirAwareAligner(model_size="small", device="cpu", compute_type="int8")
    return _aligner

@app.list_tools()
async def handle_list_tools() -> list[Tool]:
    """List available tools for subtitle generation and alignment."""
    return [
        Tool(
            name="generate_thai_subtitles",
            description=(
                "Generates perfectly synced Thai subtitles (.srt) from audio and script. "
                "Ensures: 1) 1-line short punchy format (5-7 words, half-screen width), "
                "2) No internal spaces, 3) 100% accurate wording from script, "
                "4) Elimination of Dead Air (subtitles vanish during pauses/breaths), "
                "5) UTF-8 BOM encoding for CapCut/Premiere."
            ),
            inputSchema={
                "type": "object",
                "properties": {
                    "audio_path": {
                        "type": "string",
                        "description": "Absolute path to the voice audio file (.mp3 / .wav)"
                    },
                    "script_text": {
                        "type": "string",
                        "description": "Raw script or narration text (e.g. from voice.txt)"
                    },
                    "output_srt_path": {
                        "type": "string",
                        "description": "Absolute path where subtitles.srt should be saved"
                    },
                    "max_words": {
                        "type": "integer",
                        "description": "Maximum words per subtitle line (default: 5-7)",
                        "default": 6
                    },
                    "max_chars": {
                        "type": "integer",
                        "description": "Maximum characters per subtitle line (default: 20-22, half-screen width)",
                        "default": 22
                    }
                },
                "required": ["audio_path", "script_text", "output_srt_path"]
            }
        )
    ]

@app.call_tool()
async def handle_call_tool(name: str, arguments: dict) -> list[TextContent]:
    """Execute subtitle generation tool."""
    if name == "generate_thai_subtitles":
        audio_path = arguments.get("audio_path")
        script_text = arguments.get("script_text")
        output_srt_path = arguments.get("output_srt_path")
        max_words = arguments.get("max_words", 6)
        max_chars = arguments.get("max_chars", 22)

        if not os.path.exists(audio_path):
            return [TextContent(type="text", text=f"Error: Audio file not found at '{audio_path}'")]

        try:
            aligner = get_aligner()
            out_file = aligner.generate_srt(
                audio_path=audio_path,
                raw_script_text=script_text,
                output_srt_path=output_srt_path,
                max_words=max_words,
                max_chars=max_chars
            )
            return [TextContent(
                type="text",
                text=f"SUCCESS: Generated Thai subtitles at: {out_file}"
            )]
        except Exception as e:
            return [TextContent(type="text", text=f"Alignment Failed: {str(e)}")]
    else:
        return [TextContent(type="text", text=f"Unknown tool: {name}")]

async def main():
    async with stdio_server() as (read_stream, write_stream):
        await app.run(
            read_stream,
            write_stream,
            app.create_initialization_options()
        )

if __name__ == "__main__":
    asyncio.run(main())
