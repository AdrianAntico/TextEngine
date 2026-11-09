from pathlib import Path
import sys
from textengine import Open,Save
p=Path(sys.argv[1])
for n in ["atmosphere.json","atmosphere-r.json","python-browser.json","r-browser.json","r-contract.json"]:
    original=Open(p/n)
    assert original==Open(p/("r-roundtrip-"+n)),n
    Save(original,p/("python-roundtrip-"+n))
print("Python/R/browser document equality: 5")
