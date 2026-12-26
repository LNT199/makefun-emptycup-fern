"""An empty mug texts Daniel at 3 PM with a five-minute refill ultimatum."""


entry = "Daniel, you poured my last inch into the fern at noon, then left me holding your pens. Gary has a lid. Refill me by 3:05 or I'm his."
print(entry)

try:
    with open("/output/entry.txt", "w", encoding="utf-8") as output:
        output.write(entry)
except OSError:
    pass
