import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import requests

def clean_allergies(allergies):
    allergies['REACTION1'] = allergies['REACTION1'].fillna(0)
    allergies['REACTION2'] = allergies['REACTION2'].fillna(0)
    allergies['DESCRIPTION1'] = allergies['DESCRIPTION1'].fillna('NA')
    allergies['DESCRIPTION2'] = allergies['DESCRIPTION2'].fillna('NA')
    allergies['SEVERITY1'] = allergies['SEVERITY1'].fillna('NA')
    allergies['SEVERITY2'] = allergies['SEVERITY2'].fillna('NA') 

    return allergies

def clean_careplans(careplans):
    careplans['REASONCODE'] = careplans['REASONCODE'].fillna(0)
    careplans['REASONDESCRIPTION'] = careplans['REASONDESCRIPTION'].fillna(0)

    return careplans

def clean_claims_transactions(claims_transaction):
    claims_transaction['PATIENTINSURANCEID'] = claims_transaction['PATIENTINSURANCEID'].fillna(0)
    claims_transaction = claims_transaction.drop(['MODIFIER1', 'MODIFIER2'], axis=1) 

    return claims_transaction

def clean_claims(claims):
    claims = claims.drop('REFERRINGPROVIDERID', axis=1) 

    return claims 

def clean_conditions(conditions):
    return conditions

def clean_devices(devices):
    return devices 

def clean_encounters(encounters):
    return encounters 

def clean_imaging_study(imaging_studies):
    return imaging_studies 

def clean_immunizations(immunizations):
    return immunizations 

def clean_medications(medications):
    medications['REASONCODE'] = medications['REASONCODE'].fillna(0)
    medications['REASONDESCRIPTION'] = medications['REASONDESCRIPTION'].fillna('NA') 

    return medications 

def clean_observations(observations):
    observations['UNITS'] = observations['UNITS'].fillna('NA') 
    return observations 

def clean_organizations(organizations):
    return organizations 

def clean_patients(patients):
    # Need to Implement FIPS API 
    # url = "https://fips.codes/api/search?state=" + state + "&county=" + county 

    # response = requests.get('https://fips.codes/api/search?state=Texas&county=Houston')
    # print(response.status_code)
    # # print(response.json()) # If the response is JSON 

    # patients.to_csv('Synthea-Cleaned-Data/patients.csv') 

    return patients 

def clean_payer_transitions(payer_transitions):
    payer_transitions['SECONDARY_PAYER'] = payer_transitions['SECONDARY_PAYER'].fillna("NA") 
    
    return payer_transitions 

def clean_procedures(procedures):
    procedures['REASONCODE'] = procedures['REASONCODE'].fillna("NA")
    procedures['REASONDESCRIPTION'] = procedures['REASONDESCRIPTION'].fillna("NA")

    return procedures 

def clean_providers(providers):
    return providers 

def clean_supplies(supplies):
    return supplies 


file_path = input("Enter File Path - ")

print("\nStarting Data Clean")

allergies = clean_allergies(pd.read_csv(file_path + "/allergies.csv"))
careplans = clean_careplans(pd.read_csv(file_path + "/careplans.csv"))
claims_transactions = clean_claims_transactions(pd.read_csv(file_path + "/claims_transactions.csv"))
claims = clean_claims(pd.read_csv(file_path + "/claims.csv"))
conditions = clean_conditions(pd.read_csv(file_path + "/conditions.csv"))
devices = clean_devices(pd.read_csv(file_path + "/devices.csv"))
encounters = clean_encounters(pd.read_csv(file_path + "/encounters.csv"))
imaging_study = clean_imaging_study(pd.read_csv(file_path + "/imaging_studies.csv"))
immunizations = clean_immunizations(pd.read_csv(file_path + "/immunizations.csv"))
medications = clean_medications(pd.read_csv(file_path + "/medications.csv"))
observations = clean_observations(pd.read_csv(file_path + "/observations.csv"))
organizations = clean_organizations(pd.read_csv(file_path + "/organizations.csv"))
patients = clean_patients(pd.read_csv(file_path + "/patients.csv"))
payer_transitions = clean_payer_transitions(pd.read_csv(file_path + "/payer_transitions.csv"))
procedures = clean_procedures(pd.read_csv(file_path + "/procedures.csv"))
providers = clean_providers(pd.read_csv(file_path + "/providers.csv"))
supplies = clean_supplies(pd.read_csv(file_path + "/supplies.csv"))


print("\nDone Cleaning Data, Now Exporting It")

allergies.to_csv('./cleaned_data/allergies.csv', index=False)
careplans.to_csv('./cleaned_data/careplans.csv', index=False)
claims_transactions.to_csv('./cleaned_data/claims_transactions.csv', index=False)
claims.to_csv('./cleaned_data/claims.csv', index=False)
conditions.to_csv('./cleaned_data/conditions.csv', index=False)
devices.to_csv('./cleaned_data/devices.csv', index=False)
encounters.to_csv('./cleaned_data/encounters.csv', index=False)
imaging_study.to_csv('./cleaned_data/imaging_studies.csv', index=False)
immunizations.to_csv('./cleaned_data/immunizations.csv', index=False)
medications.to_csv('./cleaned_data/medications.csv', index=False)
observations.to_csv('./cleaned_data/observations.csv', index=False)
organizations.to_csv('./cleaned_data/organizations.csv', index=False)
patients.to_csv('./cleaned_data/patients.csv', index=False)
payer_transitions.to_csv('./cleaned_data/payer_transitions.csv', index=False)
procedures.to_csv('./cleaned_data/procedures.csv', index=False)
providers.to_csv('./cleaned_data/providers.csv', index=False)
supplies.to_csv('./cleaned_data/supplies.csv', index=False)

print("\nDone")




