NER_RESPONSE = [
    {
        "key": "ORG",
        "values": [

            {
                "confidence": 0.995859682559967,
                "coordinates": {
                    "h": 0.008181818181818179,
                    "w": 0.03215686274509799,
                    "x": 0.8470588235294118,
                    "y": 0.040606060606060604,
                },
                "sourceId": "123",
                "value": "OMB",
            }
        ]
    }
]


OMR_RESPONSE = {
    "bbox": {
        "y": 0.0,
        "x": 0.0,
        "w": 1.0,
        "h": 1.0
    },
    "content": True,
    "confidence": 0.9790720343589783
}


TABLES_RESPONSE = [
  {
    "cells": [
      {
        "value": "Name",
        "coordinates": {
          "column": 0,
          "row": 0,
          "colspan": 1,
          "rowspan": 1,
          "page": 1
        },
        "confidence": 1,
        "sourceBboxCoordinates": [
          {
            "sourceId": "123",
            "bboxes": [
              {
                "y": 0,
                "x": 0,
                "w": 1,
                "h": 1
              }
            ]
          }
        ]
      }
    ],
    "rows": [
      {
        "y": 1
      }
    ],
    "columns": [
      {
        "x": 1
      }
    ],
    "coordinates": {
      "y": 0,
      "x": 0,
      "w": 1,
      "h": 1,
      "page": 1
    },
    "sourceBboxCoordinates": {
      "sourceId": "123",
      "bboxes": [
        {
          "y": 0,
          "x": 0,
          "w": 1,
          "h": 1
        }
      ]
    }
  }
]
