def main():

    trip  = {
            "trip_id":"UB12345",
            "pickup" :"chennai central",
            "drop"   :["airport","thambaram","egmore"],
            "amount" :430.25,
            "driver" :"ravi",
            "status" :"completed",
            "trip_id":"UB123456",
            
    }



    # accessing elament

    print(trip["pickup"])

    print(trip.get("pickup"))

    print(trip["drop"][1])


    # dict functions

    print(trip.keys())

    print(trip.values())

    print(trip.items())

    print(len(trip))
    print(max(trip))
    print(min(trip))

    

    # duplicate check
    print("duplicate check")
    for key,value in trip.items():
        print(f"{key} : {value}")
        
        
    # update
        
    print("adding elements")
        
    trip["service"] = "available"
    print("added:",trip)
        
        
    print("Updating elements")

    update = trip.update({"car_model":"abc"})
    print("updated element:",update)
    print(trip)

    # remove

    print("Removing elements")
    pop_item = trip.pop("status")
    print("pop item:",pop_item)
    print(trip)

    poped_item = trip.popitem()
    print("poped item:",poped_item)
    print(trip)


    # copy and claer
    print("copy and claer")
    trip.copy()
    print("updated dict:",trip)


    trip.clear()
    print("updated dict:",trip)


    # nested dictionaries
    print("nested dictionaries")
    trips = [ {"trip_id":"UB12345",
                "pickup" :"chennai central",
                "drop"   :"airport",
                "fare"   :430.25,
                "driver" :"ravi",
                "status" :"completed",},
            
            {"trip_id":"UB123456",
                "pickup" :"chennai central",
                "drop"   :"egmore",
                "fare"   :230.25,
                "driver" :"kumar",
                "status" :"completed"},
                
            {"trip_id":"UB123457",
                "pickup" :"chennai central",
                "drop"   :"thambaram",
                "fare"   :330.25,
                "driver" :"senthil",
                "status" :"completed"}
            
    ]


    for trip in trips:
        print(trip["trip_id"])
    
    
if __name__=="__main__":
    main()