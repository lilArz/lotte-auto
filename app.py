from flask import Flask, render_template, request, jsonify
import requests
import random
from datetime import datetime

app = Flask(__name__)

# API для картинок машин (бесплатное)
CAR_IMAGE_API = "https://api.unsplash.com/search/photos"
UNSPLASH_ACCESS_KEY = "YOUR_KEY_HERE"  # Можно получить бесплатно на unsplash.com

# Альтернативный бесплатный API без ключа
PIXABAY_API = "https://pixabay.com/api/"
PIXABAY_KEY = "38037630-7d78e4c194503be8dfc9be6c9"  # Демо ключ (может иметь лимиты)

# Генерация тестовых данных с реальными картинками
def generate_sample_cars(count=30):
    makes = ['Mercedes-Benz', 'BMW', 'Audi', 'Toyota', 'Hyundai', 'Kia', 'Chevrolet', 'Ford', 'Tesla', 'Honda']
    models = {
        'Mercedes-Benz': ['C-Class', 'E-Class', 'S-Class', 'GLE', 'GLC', 'A-Class', 'G-Class'],
        'BMW': ['3 Series', '5 Series', '7 Series', 'X5', 'X3', 'X7', 'M5'],
        'Audi': ['A4', 'A6', 'A8', 'Q7', 'Q5', 'Q3', 'RS6'],
        'Toyota': ['Camry', 'Corolla', 'RAV4', 'Land Cruiser', 'Prius', 'Highlander'],
        'Hyundai': ['Sonata', 'Elantra', 'Tucson', 'Santa Fe', 'Palisade'],
        'Kia': ['Rio', 'Optima', 'Sportage', 'Sorento', 'Telluride'],
        'Chevrolet': ['Malibu', 'Cruze', 'Equinox', 'Tahoe', 'Camaro'],
        'Ford': ['Focus', 'Fusion', 'Explorer', 'Mustang', 'F-150'],
        'Tesla': ['Model 3', 'Model S', 'Model X', 'Model Y'],
        'Honda': ['Accord', 'Civic', 'CR-V', 'Pilot', 'HR-V']
    }
    
    # Базовые картинки машин (используем Unsplash/Pixabay или локальные)
    car_images = [
        "https://images.unsplash.com/photo-1553440569-bcc63803a83d?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80",
        "https://images.unsplash.com/photo-1549399542-7e3f8b79c341?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80",
        "https://images.unsplash.com/photo-1555212697-194d092e3b8f?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80",
        "https://images.unsplash.com/photo-1553440569-bcc63803a83d?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80",
        "https://images.unsplash.com/photo-1549399542-7e3f8b79c341?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80",
        "https://images.unsplash.com/photo-1555212697-194d092e3b8f?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80",
        "https://images.unsplash.com/photo-1503376780353-7e6692767b70?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80",
        "https://images.unsplash.com/photo-1511919884226-fd3cad34687c?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80",
        "https://images.unsplash.com/photo-1544636331-e26879cd4d9b?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80",
        "https://images.unsplash.com/photo-1492144534655-ae79c964c9d7?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80",
        "https://images.unsplash.com/photo-1511919884226-fd3cad34687c?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80",
        "https://images.unsplash.com/photo-1549399542-7e3f8b79c341?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80",
        "https://images.unsplash.com/photo-1503376780353-7e6692767b70?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80",
        "https://images.unsplash.com/photo-1544636331-e26879cd4d9b?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80",
        "https://images.unsplash.com/photo-1553440569-bcc63803a83d?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80",
        "https://images.unsplash.com/photo-1492144534655-ae79c964c9d7?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80",
        "https://images.unsplash.com/photo-1555212697-194d092e3b8f?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80",
        "https://images.unsplash.com/photo-1511919884226-fd3cad34687c?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80",
        "https://images.unsplash.com/photo-1503376780353-7e6692767b70?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80",
        "https://images.unsplash.com/photo-1544636331-e26879cd4d9b?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80",
        "https://images.unsplash.com/photo-1492144534655-ae79c964c9d7?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80",
        "https://images.unsplash.com/photo-1511919884226-fd3cad34687c?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80",
        "https://images.unsplash.com/photo-1503376780353-7e6692767b70?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80",
        "https://images.unsplash.com/photo-1544636331-e26879cd4d9b?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80",
        "https://images.unsplash.com/photo-1553440569-bcc63803a83d?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80",
        "https://images.unsplash.com/photo-1492144534655-ae79c964c9d7?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80",
        "https://images.unsplash.com/photo-1555212697-194d092e3b8f?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80",
        "https://images.unsplash.com/photo-1511919884226-fd3cad34687c?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80",
        "https://images.unsplash.com/photo-1503376780353-7e6692767b70?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80",
        "https://images.unsplash.com/photo-1544636331-e26879cd4d9b?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80"
    ]
    
    cars = []
    for i in range(count):
        make = random.choice(makes)
        model = random.choice(models[make])
        year = random.randint(2018, 2024)
        price = random.randint(15000, 150000)
        fuel = random.choice(['Gasoline', 'Diesel', 'Hybrid', 'Electric'])
        body = random.choice(['Sedan', 'SUV', 'Coupe', 'Hatchback', 'Convertible'])
        
        cars.append({
            'make': make,
            'model': model,
            'year': year,
            'price': price,
            'fuel': fuel,
            'body': body,
            'image_url': car_images[i % len(car_images)],  # Циклично берем картинки
            'mileage': random.randint(1000, 80000),
            'transmission': random.choice(['Automatic', 'Manual']),
            'discount': random.choice([0, 0, 0, random.randint(5, 15)]),
            'id': i + 1
        })
    
    return cars

@app.route('/')
def index():
    # Получаем параметры фильтрации
    make = request.args.get('make', '')
    fuel_type = request.args.get('fuel', '')
    body_type = request.args.get('body', '')
    
    # Фильтруем машины
    cars = generate_sample_cars(100)
    
    if make:
        cars = [car for car in cars if car['make'].lower() == make.lower()]
    if fuel_type:
        cars = [car for car in cars if car['fuel'].lower() == fuel_type.lower()]
    if body_type:
        cars = [car for car in cars if car['body'].lower() == body_type.lower()]
    
    # Статистика для фильтров
    all_cars = generate_sample_cars(100)
    stats = {
        'total': len(all_cars),
        'mercedes': len([c for c in all_cars if c['make'] == 'Mercedes-Benz']),
        'hyundai': len([c for c in all_cars if c['make'] == 'Hyundai']),
        'kia': len([c for c in all_cars if c['make'] == 'Kia']),
        'chevrolet': len([c for c in all_cars if c['make'] == 'Chevrolet']),
        'sedan': len([c for c in all_cars if c['body'] == 'Sedan']),
        'suv': len([c for c in all_cars if c['body'] == 'SUV']),
        'minivan': len([c for c in all_cars if c['body'] == 'MiniVan']),
        'gasoline': len([c for c in all_cars if c['fuel'] == 'Gasoline']),
        'diesel': len([c for c in all_cars if c['fuel'] == 'Diesel']),
        'hybrid': len([c for c in all_cars if c['fuel'] == 'Hybrid']),
    }
    
    # Today's sale (специальные предложения)
    import random
    today_sale = random.sample(cars, min(5, len(cars)))
    for car in today_sale:
        car['sale_price'] = int(car['price'] * 0.85)  # 15% скидка
    
    return render_template('index.html', 
                         cars=cars[:30],
                         stats=stats,
                         today_sale=today_sale[:3],
                         selected_make=make,
                         selected_fuel=fuel_type,
                         selected_body=body_type)

@app.route('/api/cars')
def get_cars_api():
    cars = generate_sample_cars(50)
    return jsonify(cars)

@app.route('/car/<int:car_id>')
def car_detail(car_id):
    cars = generate_sample_cars(50)
    car = cars[car_id % len(cars)] if cars else generate_sample_cars(1)[0]
    car['id'] = car_id
    car['description'] = f"Премиальный автомобиль {car['make']} {car['model']} {car['year']} года выпуска. Отличное состояние, полная комплектация. Пробег {car['mileage']} км. {car['transmission']} коробка передач."
    car['features'] = ['Кожаный салон', 'Панорамная крыша', 'Камера 360°', 'Apple CarPlay', 'Android Auto', 'Подогрев сидений', 'Круиз-контроль', 'Система парковки']
    car['similar_cars'] = generate_sample_cars(3)
    
    return render_template('car_detail.html', car=car)

if __name__ == '__main__':
    app.run(debug=True, port=5000)