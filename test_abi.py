import json

def print_funcs(file_path, funcs):
    with open(file_path, 'r', encoding='utf-8') as f:
        abi = json.load(f)
    for item in abi:
        if item.get('type') == 'function' and item.get('name') in funcs:
            print(f"{item['name']}:")
            for inp in item.get('inputs', []):
                print(f"  - {inp.get('name')}: {inp.get('type')}")

print('--- SMART2 ---')
print_funcs('E:/hadoantn/Ha/blockchain_assets/contract_abi.json', ['createCampaign', 'proposeDisbursement', 'recordDonation'])

print('\n--- SMART3 ---')
print_funcs('E:/hadoantn/Ha/blockchain_assets/smart3_abi.json', ['recordMultisigApproval', 'finalizeBurnWithBankTx'])
