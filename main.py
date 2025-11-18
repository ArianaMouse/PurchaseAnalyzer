def create_funnel():
    purchases = {}

    with open('purchase_log.txt', 'r', encoding='utf-8') as f:
        for line in f:
            if '"user_id": "user_id"' in line:
                continue

            import json
            try:
                record = json.loads(line.strip())
                user_id = record.get('user_id')
                category = record.get('category')

                if user_id and category and user_id != 'user_id':
                    purchases[user_id] = category
            except:
                continue

    with open('visit_log__1_.csv', 'r', encoding='utf-8') as visit_file, \
            open('funnel.csv', 'w', encoding='utf-8') as output_file:

        output_file.write('user_id,source,category\n')

        for i, line in enumerate(visit_file):
            if i == 0:
                continue

            parts = line.strip().split(',')
            if len(parts) >= 2:
                user_id = parts[0]
                source = parts[1]

                if user_id in purchases:
                    category = purchases[user_id]
                    output_file.write(f'{user_id},{source},{category}\n')

create_funnel()
print("Готово! Файл funnel.csv создан!")