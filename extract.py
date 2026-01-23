import pymupdf

def extract_text(file):
    f=pymupdf.open(file)
    f2=open('text.txt','w')
    text=""
    for line in f:
        text=line.get_text()+'\n'
        f2.write(text)
    f.close()
    f2.close()
    print("Text extracted successfully")



def alternate_pdf():
    file = pymupdf.open()
    page = file.new_page()

    with open('text.txt', 'r') as f:
        lines = f.readlines()

    y = 72  

    for i, line in enumerate(lines):
        if i % 2 == 0:   
            page.insert_text(
                (72, y),
                line.strip(),
            )
            y += 15 

    file.save('alternate.pdf')
    file.close()

alternate_pdf()

    

#extract_text('TECH_FACTS.pdf')

