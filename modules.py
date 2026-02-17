modules = {


    "Shield Generator": {


        "Basic Shield Generator": {
            "health": 100,
            "shield": 25,
            "recharge_rate": 2,
            "power": 25,
            "max_eff": 0,
            "point": 1, # how many points does it cost for an NPC to have this module

        },
    },


    "Reactor": {

        "Basic Reactor": {
            "health": 100,
            "power": 250,
            "max_eff": 33,
            "point": 1,
        },
    },

    "Guns": {

        "Basic Cannon": {
            "health": 250,
            "max_eff": 33, # when health is 0, how efficient the device will remain 
            "point": 1,
        }

    },

    "Hull": {
        "Basic Hull": {
            "health": 500,
            "point": 1
        }
    },

    "Engine": {
        "Basic Engine": {
            "health": 150,
            "max_eff": 25,
            "evasion": 0.25 # % chance to dodge a shot when at 100% eff
        }
    }
}