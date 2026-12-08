import sys,asyncio
from playwright.async_api import async_playwright
async def m(src,dst):
  async with async_playwright() as p:
    b=await p.chromium.launch();pg=await b.new_page(viewport={'width':1280,'height':720})
    await pg.goto('file://'+src);await pg.wait_for_timeout(600)
    await pg.screenshot(path=dst);await b.close()
asyncio.run(m(sys.argv[1],sys.argv[2]))
