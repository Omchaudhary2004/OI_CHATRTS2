import http.client

# Shared Connection
conn = http.client.HTTPSConnection("api.dhan.co")

# Shared Constants (use UPPERCASE for constants by convention)
BANKNIFTY = 25
NIFTY = 13

headers = {
    "access-token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzUxMiJ9.eyJpc3MiOiJkaGFuIiwicGFydG5lcklkIjoiIiwiZXhwIjoxNzc0ODU4MTc4LCJpYXQiOjE3NzQ3NzE3NzgsInRva2VuQ29uc3VtZXJUeXBlIjoiU0VMRiIsIndlYmhvb2tVcmwiOiIiLCJkaGFuQ2xpZW50SWQiOiIxMTEwODk5OTYzIn0.gT90DNdwcQ8H5OC39ixqtm1JSZUcVCC5HlSolIFQnEvsOeV89Ef22GvwhLEYw_ZuwlcOusVV2GxKpNK9-MEAtw",
    "client-id": "1110899963",
    "Content-Type": "application/json"
}