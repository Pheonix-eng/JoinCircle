import puppeteer from 'puppeteer-core';
import {pathToFileURL} from 'node:url';
import assert from 'node:assert/strict';
const browser = await puppeteer.launch({browser:'firefox', executablePath:process.env.FIREFOX_PATH, headless:true,defaultViewport:null});
try {
  const page = await browser.newPage();
  console.log(await browser.version());
  await page.goto(pathToFileURL(process.cwd()+'/dist/index.html').href);
  await page.evaluate(()=>document.fonts.ready);
  for(const width of [390,768,1348]){
    await page.setViewport({width,height:850});
    assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
    if(width<992){
      await page.click('#toggle');
      assert(await page.evaluate(()=>document.querySelector('#links').offsetHeight>0));
      await page.keyboard.press('Escape');
      assert(await page.evaluate(()=>!document.querySelector('#links').offsetHeight));
    }
    console.log(width,'passed');
  }
} finally {await browser.close()}
