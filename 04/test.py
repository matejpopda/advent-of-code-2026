from dataclasses import dataclass

@dataclass
class TestCase:
    barcode: str
    result: int
    
test_cases = [
    TestCase(barcode="?", result=1),
    TestCase(barcode="?rv", result=2),
    TestCase(barcode="??b?????", result=1),
    
    TestCase(barcode="o??v???y", result=5),
    TestCase(barcode="??bg?v??", result=4),
    TestCase(barcode="rgbrgbrgbr", result=3),
    
]