# Serie 3 (14/12 al 28/12/2026) · reels dinamicos. Voz: voz3/<v>.mp3. *texto* = dorado.
REELS = {
    'S3_01_monotributo': dict(tema='arca', kw='MONOTRIBUTO', scenes=[
        dict(v='r1_1b', k='hook', label='MONOTRIBUTO', t='La recategorización mira tus *últimos 12 meses* de facturación'),
        dict(v='r1_3b', k='big', big='12 MESES', bs=170, t='sumá lo facturado y compará con el *tope de tu categoría*'),
        dict(v='r1_4', k='big', big='$12.009.410', bs=120, t='tope anual de la *categoría A*', n='Escala vigente desde el 1/8/2026.'),
        dict(v='r1_5b', k='big', big='05/02/2027', bs=130, t='vence la recategorización del *período enero 2027*'),
        dict(v='r1_6', k='cta', kw='MONOTRIBUTO', t='y revisamos tu caso'),
    ]),
    'S3_02_aguinaldo': dict(tema='sueldos', kw='SUELDOS', scenes=[
        dict(v='r2_1', k='hook', label='AGUINALDO', t='La 2.ª cuota del aguinaldo vence el *18 de diciembre*'),
        dict(v='r2_2', k='big', big='50 %', bs=230, t='de la *mayor remuneración mensual* de julio a diciembre'),
        dict(v='r2_3', k='text', t='¿No trabajó todo el semestre?|Se paga *proporcional*'),
        dict(v='r2_4', k='text', t='Diciembre todavía no terminó:|se *estima* y después se *ajusta*'),
        dict(v='r2_5', k='text', t='La reforma laboral *no cambió* ni el cálculo ni las fechas'),
        dict(v='r2_6', k='cta', kw='SUELDOS', t='y liquidamos el aguinaldo de tu equipo'),
    ]),
    'S3_03_plan_pagos': dict(tema='arca', kw='PLAN', scenes=[
        dict(v='r3_1', k='hook', label='PLAN DE PAGOS', t='¿Deudas con ARCA? El plan para pymes *se amplió*'),
        dict(v='r3_2', k='big', big='31/10/2026', bs=130, t='entran las deudas *vencidas hasta esa fecha*'),
        dict(v='r3_3', k='big', big='30/06/2027', bs=130, t='último día para *adherir*', n='RG ARCA 5924/2026.'),
        dict(v='r3_4', k='text', size=58, t='*Pymes tramo 1 y 2* con certificado vigente,|*pequeños contribuyentes* y|*entidades sin fines de lucro*'),
        dict(v='r3_5', k='text', t='Online en *Mis Facilidades*,|con clave fiscal'),
        dict(v='r3_6', k='cta', kw='PLAN', t='y vemos si te conviene'),
    ]),
    'S3_04_courier': dict(tema='comex', kw='IMPORTAR', scenes=[
        dict(v='r4_0', k='hook', label='COMPRAS AL EXTERIOR', size=80, t='¿Compraste en *Temu, Shein* o *Amazon?*|Antes de tu próxima compra, *mirá esto*'),
        dict(v='r4_2', k='big', big='USD 3.000', bs=150, t='máximo *por envío* por courier', n='Pero no todo ese importe queda libre de impuestos.'),
        dict(v='r4_3b', k='big', big='USD 400 FOB', bs=140, t='sin *derecho de importación* ni *tasa de estadística*', n='Solo envíos sin finalidad comercial (uso personal). El IVA, y los impuestos internos si corresponden, se pagan igual.'),
        dict(v='r4_7', k='big', big='5 VECES', bs=170, t='por año se puede usar la *franquicia*', n='Después, se pagan todos los tributos.'),
        dict(v='r4_8', k='text', t='Cada paquete:|*menos de 50 kg*|y *hasta 3 unidades iguales*'),
        dict(v='r4_9', k='text', size=62, t='ARCA *no te pide pagos* por mail, WhatsApp ni redes', n='Los impuestos se gestionan con la empresa de courier.'),
        dict(v='r4_6', k='cta', kw='IMPORTAR', t='y analizamos tu operación'),
    ]),
    'S3_05_vacaciones': dict(tema='sueldos', kw='SUELDOS', scenes=[
        dict(v='r5_1', k='hook', label='VACACIONES', t='La reforma laboral cambió *cómo se otorgan*'),
        dict(v='r5_2', k='big', big='14 · 21 · 28 · 35', bs=110, t='días corridos según *antigüedad* (sin cambios)'),
        dict(v='r5_3', k='big', big='30 DÍAS', bs=170, t='de *aviso previo*', n='Antes eran 45.'),
        dict(v='r5_4', k='text', t='Con acuerdo, se pueden dividir|en tramos de *al menos 7 días*'),
        dict(v='r5_5', k='text', t='Y se pagan *antes*|de que empiece el descanso'),
        dict(v='r5_6', k='cta', kw='SUELDOS', t='y organizamos las vacaciones de tu equipo'),
    ]),
    'S3_06_cierre_anio': dict(tema='pregunta', kw='DIAGNÓSTICO', scenes=[
        dict(v='r6_1', k='hook', label='CIERRE DEL AÑO', t='*5 cosas* para revisar antes del *31/12*'),
        dict(v='r6_2', k='point', num='1', t='Monotributo: tu facturación de los *últimos 12 meses*'),
        dict(v='r6_3', k='point', num='2', t='El *aguinaldo* de tu equipo, pagado a tiempo'),
        dict(v='r6_4', k='point', num='3', t='Revisá tu *Domicilio Fiscal Electrónico.* Las notificaciones valen aunque no las abras'),
        dict(v='r6_5', k='point', num='4', t='¿Deudas con ARCA? Mirá el *plan de pagos* vigente'),
        dict(v='r6_6', k='point', num='5', t='Tus *comprobantes de compras*, ordenados para el cierre'),
        dict(v='r6_7', k='cta', kw='DIAGNÓSTICO', t='y hacemos el chequeo con vos'),
    ]),
}

# 25/11/2026 · ID FAL (fuente: guía CPCEF del 19/11/2026). Voz: voz3/f_*.mp3
REELS['S3_07_id_fal'] = dict(tema='sueldos', kw='FAL', scenes=[
    dict(v='f_1', k='hook', label='ID FAL', t='¿Ya tenés tu *ID FAL?*|El Fondo de Asistencia Laboral arranca el *1/12*'),
    dict(v='f_2', k='text', t='El ID FAL *no lo da ARCA:*|lo asigna la *entidad habilitada por la CNV*', n='Ahí abrís la cuenta individual del empleador (FCI abierto o fideicomiso financiero).'),
    dict(v='f_3', k='big', big='2,5 %', bs=230, t='MiPyMEs con *certificado vigente* y entidades sin fines de lucro', n='Resto de los empleadores: 1 %. Se descuenta de las contribuciones patronales: no es un costo extra.'),
    dict(v='f_4', k='text', t='En *Simplificación Registral*|validás los datos y *aceptás el ID FAL*', n='Clave fiscal nivel 3. Antes de presentar el F.931 (versión 48).'),
    dict(v='f_5', k='big', big='ENERO 2027', bs=140, t='vence el primer F.931 con FAL: *período diciembre 2026*', n='Se paga por VEP, en las fechas de la seguridad social.'),
    dict(v='f_6', k='big', big='12 MESES', bs=170, t='de *carencia:* hasta fines de 2027 el fondo *no cubre despidos*', n='Esas indemnizaciones se pagan con fondos propios.'),
    dict(v='f_7', k='text', t='Sin ID FAL,|ARCA *cobra igual*|y la CNV te asigna|*un fondo de oficio*', n='Presentar o pagar fuera de término genera intereses y multas.'),
    dict(v='f_8', k='cta', kw='FAL', t='y lo dejamos listo antes de enero'),
])

# 30/11/2026 · FAL y 931 atrasado o en plan (referencia: reel de @jessicaklempa_sueldos, no copiado).
# Fuentes: RG ARCA 5907/2026 (VEP 266-019-019, intereses Ley 11.683), Decreto 1228/2026. Criterio del estudio:
# 13 aportes (12 meses + aguinaldo) y el FAL no se puede incluir en ningún plan de pagos. Voz: voz3/p_*.mp3
REELS['S3_08_fal_931'] = dict(tema='sueldos', kw='FAL', scenes=[
    dict(v='p_1', k='hook', label='F.931 + FAL', t='¿Vas a pagar el 931 *tarde* o en un *plan?*|Primero, mirá el *FAL*'),
    dict(v='p_2', k='big', big='266-019-019', bs=125, t='el FAL tiene *su propio VEP*', n='Va dentro del F.931 desde el período diciembre 2026.'),
    dict(v='p_3', k='text', size=64, t='No va a la|*seguridad social:*|va a la cuenta|de tu *ID FAL*', n='La cuenta del empleador en la entidad habilitada que elegiste.'),
    dict(v='p_4', k='text', size=72, t='El FAL *no se puede*|*incluir* en ningún|*plan de pagos*'),
    dict(v='p_5', k='big', big='INTERESES', bs=150, t='si lo pagás *fuera de término*', n='Como cualquier deuda con ARCA (Ley 11.683).'),
    dict(v='p_6', k='big', big='13 APORTES', bs=150, t='consecutivos para poder *usar el fondo*', n='12 meses + el aguinaldo, contados desde que ARCA registra el pago.'),
    dict(v='p_7', k='text', t='Si el FAL *se atrasa,*|tu fondo *también*'),
    dict(v='p_8', k='text', size=64, t='Nuestra recomendación:|si financiás el resto del 931,|pagá el FAL|*aparte y en término*'),
    dict(v='p_9', k='cta', kw='FAL', t='y armamos tu próximo 931 con vos'),
])

# 01/12/2026 · Facturas sin condición frente al IVA del receptor: rechazo automático desde el 1/12/2026 (RG 5616/2024).
# Versión actualizada del reel del 20/11 (que decía «hoy la autoriza igual» y «30/11 último día»). Voz: voz3/fc_*.mp3
REELS['S3_09_factura_iva'] = dict(tema='arca', kw='FACTURA', scenes=[
    dict(v='fc_1', k='hook', label='FACTURA ELECTRÓNICA', size=80, t='*Desde hoy,* ARCA rechaza la factura sin la *condición frente al IVA* de tu cliente'),
    dict(v='fc_2', k='big', big='1/12/2026', bs=140, t='sin ese dato, ARCA *no autoriza* el comprobante', n='La solicitud de CAE con el campo vacío se rechaza automáticamente.'),
    dict(v='fc_3', k='text', t='Sin CAE|*no hay factura válida*', n='Si tu cliente es responsable inscripto, se queda sin su crédito fiscal.'),
    dict(v='fc_4', k='text', size=62, t='No es tu condición:|es la *de tu cliente*', n='Consumidor final, monotributista o responsable inscripto.'),
    dict(v='fc_5', k='text', size=62, t='¿Facturás con un sistema|*de un proveedor?*|Confirmá que ya|*envía el dato*'),
    dict(v='fc_6', k='big', big='RG 5616/2024', bs=120, t='de ARCA:|de ahí sale *la obligación*'),
    dict(v='fc_7', k='cta', kw='FACTURA', t='y revisamos tu facturación'),
])

# 30/11/2026 · Mercado Libre + Convenio Multilateral (vendedores de Tucumán). Voz: voz3/ml_*.mp3
REELS['S3_10_mercadolibre_cm'] = dict(tema='arca', kw='CONVENIO', scenes=[
    dict(v='ml_1b', k='hook', label='MERCADO LIBRE · TUCUMÁN', size=66, t='¿Sos de *Tucumán* y vendés por *Mercado Libre* a todo el país?|¿Las retenciones se llevan *parte de cada venta?*'),
    dict(v='ml_2', k='big', big='CONVENIO|MULTILATERAL', bs=105, t='si vendés a otras provincias, tus ingresos se *reparten entre jurisdicciones*'),
    dict(v='ml_3', k='text', size=62, t='¿Inscripto solo como|*local de Tucumán?*|Las retenciones de otras provincias *no las podés descontar*', n='Terminan siendo un costo de tu venta.'),
    dict(v='ml_4b', k='big', big='IIBB', bs=230, t='Mercado Libre te *retiene Ingresos Brutos* por tus ventas a cada provincia', n='Con Convenio Multilateral, esas retenciones las descontás en tu declaración jurada.'),
    dict(v='ml_5b', k='text', size=62, t='*Revisamos* qué te retuvo cada provincia|y *recuperamos* lo que pagaste de más en Ingresos Brutos'),
    dict(v='ml_6b', k='text', size=62, t='*Presentamos* tus declaraciones por vos|y te *acompañamos* en cada jurisdicción donde vendés'),
    dict(v='ml_7', k='cta', kw='CONVENIO', t='Somos un estudio de *Tucumán:* revisamos tus retenciones'),
])
