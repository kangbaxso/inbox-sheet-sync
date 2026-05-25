from inbox_sheet_sync import classify

def test_web3_classify():
    assert classify({"subject":"Airdrop allowlist"}) == "web3"
