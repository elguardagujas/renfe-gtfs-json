#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from base_scripts.tools import update

update.process({
  "renfeld": [
    "https://ssl.renfe.com/gtransit/Fichero_AV_LD/google_transit.zip",
    "https://nap.transportes.gob.es/api/v2/fichero/1098/descarga",
  ],
  "cercanias": [
    "https://ssl.renfe.com/ftransit/Fichero_CER_FOMENTO/fomento_transit.zip",
    "https://nap.transportes.gob.es/api/v2/fichero/1130/descarga",
  ],
}, dumper="gtfs_json_dump.py")

