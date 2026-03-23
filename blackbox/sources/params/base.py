PARAMS = {
    "header": {
        # 'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3'
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:123.0) Gecko/20100101 Firefox/123.0'
    },
    "blackbox": {
        "format_date": "%d/%m/%Y",
        "wait_not_so_fast": {
            "enable": True,
            "seconds": {"min": 2, "max": 10},
            "next_stop": {"min": 40, "max": 70}
        },
        "default_dates": {
            "start": "",
            "end": "",
            "periods": 10
        }
    }
}
