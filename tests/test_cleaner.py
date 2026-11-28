from app.core.cleaner import TextCleaner

def test1():
    # test if it cleans characters
    a = "Hello\x00World\x0b"
    b = TextCleaner.clean(a)
    if b == "HelloWorld":
        print("test 1 pass")
    else:
        print("test 1 fail")

def test2():
    # test spaces
    a = "This    is   a    test."
    b = TextCleaner.clean(a)
    assert b == "This is a test."

def test3():
    a = "Header\n\n\nBody\n\nFooter"
    b = TextCleaner.clean(a)
    assert b == "Header\nBody\nFooter"

def test4():
    # testing page numbers
    a = "Page 1 of 2\nActual Content\nPage 2 of 2"
    b = TextCleaner.clean(a)
    assert b == "Actual Content"

def test5():
    # empty
    a = ""
    b = TextCleaner.clean(a)
    assert b == ""

# run tests
test1()
test2()
test3()
test4()
test5()
