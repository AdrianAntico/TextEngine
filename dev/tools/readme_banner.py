"""Render the README artwork with Playwright Chromium at 2x resolution."""
from pathlib import Path

from playwright.sync_api import sync_playwright

OUT = Path(__file__).resolve().parents[2] / "docs/images/readme/banner.png"
OUT.parent.mkdir(parents=True, exist_ok=True)
DRAW = r"""() => {
  const c=document.querySelector('canvas').getContext('2d');
  const W=1044,H=326;
  c.scale(2,2);
  c.fillStyle='#061125'; c.fillRect(0,0,W,H);
  let seed=862;
  function rand(){seed=(seed*16807)%2147483647;return seed/2147483647;}
  function light(x,y,r,color){
    let g=c.createRadialGradient(x,y,0,x,y,r);
    g.addColorStop(0,color);g.addColorStop(1,'transparent');
    c.fillStyle=g;c.fillRect(x-r,y-r,2*r,2*r);
  }
  light(820,165,410,'#122a70');
  for (let i=0;i<690;i++){
    c.fillStyle='rgba(117,192,255,'+rand()*.53+')';
    c.fillRect(rand()*W,rand()*H,1,1);
  }
  c.globalCompositeOperation='lighter';
  const pi=Math.PI;
  function thread(fn,color,width,start=-4){
    c.beginPath();
    for(let x=start;x<=1050;x+=2)c.lineTo(x,fn(x));
    c.strokeStyle=color;c.lineWidth=width;c.stroke();
  }
  // A current of fine lines leads into the illustration.
  for(let i=0;i<32;i++){
    let t=i/32;
    thread(x=>286+9*Math.sin(x/77+t*2)+
      (12+78/(1+Math.exp(-(x-535)/52)))*Math.cos(x/97+t*2.3)-88/(1+Math.exp(-(x-575)/43)),
      'hsla('+(181+t*64)+',95%,52%,.24)',.95);
  }
  // Each glyph follows its own tangent along the page.
  for(let j=0;j<10;j++){
    let t=j/9;
    const y=x=>115+148*t-82*Math.sin((x-551)/86-.67*t)-.076*(x-552);
    const hue=184+t*65;
    const glyphs='Aa  ·  0123  ∑   Δ    italic    ƒ(x)    Aa   123   ∫   π   ';
    c.font=(12+t*3)+'px Georgia';
    let n=j;
    for(let x=452+rand()*32;x<1080;){
      let char=glyphs[(n++)%glyphs.length];
      const angle=Math.atan((y(x+1)-y(x-1))/2);
      c.save(); c.translate(x,y(x));c.rotate(angle);
      c.fillStyle='hsla('+hue+',100%,76%,'+(Math.min(1,(x-440)/130)*(.41+.54*rand()))+')';
      c.fillText(char,0,0);c.restore();
      x+=(c.measureText(char).width+1.8)*Math.cos(angle);
    }
    thread(x=>y(x)+3,'hsla('+hue+',100%,67%,.5)',.55,468);
  }
  c.globalCompositeOperation='source-over';
  c.shadowColor='#418aff'; c.shadowBlur=19;
  c.font='bold 73px Arial'; c.fillStyle='#f5faff';
  c.fillText('TextEngine',30,125);
  c.shadowBlur=0;c.fillStyle='#abe1ff';c.font='21px Arial';
  c.fillText('Rich text and math for R and Python',31,182);
}"""
with sync_playwright() as pw:
    browser = pw.chromium.launch()
    page = browser.new_page(viewport={"width": 1044, "height": 326}, device_scale_factor=2)
    page.set_content('<style>body{margin:0}canvas{width:1044px;height:326px}</style>'
                     '<canvas width="2088" height="652"></canvas>')
    page.evaluate(DRAW)
    page.screenshot(path=OUT)
    browser.close()
