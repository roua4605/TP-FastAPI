DECLARE
    -- Variables pour saisir les paramètres
    v_gouv        etudiant.gouvernorat%TYPE := '&gouv';
    v_specialite  etudiant.specialite%TYPE := '&spec';
    v_nom         etudiant.nom%TYPE := '&nom';

    -- Curseur avec 3 paramètres
    CURSOR c_etu (p_gouv etudiant.gouvernorat%TYPE,
                  p_spec etudiant.specialite%TYPE,
                  p_nom  etudiant.nom%TYPE) IS
        SELECT nom, prenom, gouvernorat, specialite
        FROM etudiant
        WHERE gouvernorat = p_gouv
          AND specialite = p_spec
          AND nom LIKE '%' || p_nom || '%';

    -- Variable pour stocker une ligne
    v_etudiant c_etu%ROWTYPE;

BEGIN
    OPEN c_etu(v_gouv, v_specialite, v_nom);

    LOOP
        FETCH c_etu INTO v_etudiant;
        EXIT WHEN c_etu%NOTFOUND;

        DBMS_OUTPUT.PUT_LINE(
            'Nom: ' || v_etudiant.nom ||
            ' | Prenom: ' || v_etudiant.prenom ||
            ' | Gouv: ' || v_etudiant.gouvernorat ||
            ' | Spec: ' || v_etudiant.specialite
        );
    END LOOP;

    CLOSE c_etu;
END;
/