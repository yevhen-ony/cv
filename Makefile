.PHONY: build clean

BUILD_SCRIPT := build.py
OUTPUT := cv.html

build:
	python3 $(BUILD_SCRIPT)

clean:
	rm -f $(OUTPUT)
