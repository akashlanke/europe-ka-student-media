import asyncio, os, ssl, sys
import edge_tts.network as net, edge_tts.communicate as com
ctx = ssl.create_default_context(cafile=os.path.expanduser("~/.ccr/ca-bundle.crt"))
net.SSL_CTX = ctx; com.SSL_CTX = ctx
import edge_tts
async def main(text, out, voice="hi-IN-MadhurNeural", rate="+8%"):
    proxy = os.environ.get("HTTPS_PROXY") or os.environ.get("https_proxy")
    await edge_tts.Communicate(text, voice, rate=rate, proxy=proxy).save(out)
asyncio.run(main(sys.argv[1], sys.argv[2], *sys.argv[3:]))
