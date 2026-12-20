# Power Query source reference

These eight .pq files reconstruct the M transformations documented in the original report; they are not exports of the compressed PBIX model. They preserve French field names.

To rebuild manually, create a text parameter named DataRoot pointing to the full data/Donnees_Formation_PowerBI_Wilaya folder. Create blank queries named after each file, and paste its content into Advanced Editor. Create Projets before SuiviProjets. Then create Calendrier and Mesures and relationships according to the [model guide](../docs/data-model.md). The included PBIX already has its own queries; do not replace them unless intentionally rebuilding. The reference scripts have not been executed here in Power Query.
