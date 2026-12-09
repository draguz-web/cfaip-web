(function(){
  var guardado = null;
  try { guardado = localStorage.getItem('idioma'); } catch (e) {}
  var pedido = (location.search.match(/[?&]lang=(es|en)\b/) || [])[1];
  var nav = (navigator.languages && navigator.languages[0]) || navigator.language || '';
  var idioma = pedido || guardado || (/^en\b/i.test(nav) ? 'en' : 'es');
  if (pedido) { try { localStorage.setItem('idioma', pedido); } catch (e) {} }
  window.IDIOMA = idioma;
  window.LOCALE = idioma === 'en' ? 'en-US' : 'es-MX';

  var D = {
    'CFAIP · Consultor Financiero, Análisis, Investigación y Proyectos | Monterrey': 'CFAIP · Financial Consulting, Analysis, Research and Projects | Monterrey',
    'Noticias · CFAIP': 'News · CFAIP',
    'Aviso de privacidad | CFAIP': 'Privacy Notice | CFAIP',
    'Consultor Financiero, Análisis, Investigación y Proyectos': 'Financial Consulting, Analysis, Research and Projects',
    'CFAIP · Consultor Financiero, Análisis, Investigación y Proyectos': 'CFAIP · Financial Consulting, Analysis, Research and Projects',
    'CFAIP – Consultor Financiero, Análisis, Investigación y Proyectos': 'CFAIP – Financial Consulting, Analysis, Research and Projects',
    'Servicios': 'Services',
    'Noticias': 'News',
    'Contacto': 'Contact',
    'Consultor Financiero': 'Financial Consulting',
    'Análisis': 'Analysis',
    'Investigación': 'Research',
    'Proyectos': 'Projects',
    'Ver servicios': 'View services',
    'Solicitar un servicio': 'Request a service',
    'Integramos nuestros servicios y áreas de especialización para brindar soluciones coordinadas, gestionando cada etapa de acuerdo con las necesidades de nuestros clientes.': 'We bring our services and areas of expertise together to deliver coordinated solutions, managing every stage according to our clients’ needs.',
    'Toque una imagen para ver sus servicios, y un servicio para ver más detalles.': 'Tap an image to see its services, and a service to see more details.',
    '¿Qué le interesa?': 'What are you interested in?',
    'Documentos a solicitar (si el trámite lo requiere)': 'Documents we may request (if the procedure requires them)',
    '(Si actualmente no cuentas con alguno de estos documentos, no te preocupes; contáctanos y con gusto buscamos una alternativa para resolverlo.)': '(If you don’t currently have some of these documents, don’t worry; contact us and we’ll gladly find an alternative.)',
    'Especificar qué asunto necesita solucionar, mencionando el contexto completo de lo que se requiere. La información proporcionada será fundamental para determinar la atención y el seguimiento correspondientes.': 'Tell us what matter you need to resolve, with the full context of what is required. The information you provide will be essential to determine the right attention and follow-up.',
    'Preguntar por este servicio': 'Ask about this service',
    'Ver otros servicios': 'See other services',
    'Platíquenos su situación.': 'Tell us about your situation.',
    '¿Qué necesita resolver?': 'What do you need to resolve?',
    'Le orientamos sobre la documentación necesaria y las alternativas más convenientes para llevar a cabo su trámite. Complete la solicitud y recibiremos su información directamente en nuestro WhatsApp.': 'We guide you on the documents you need and the best options to complete your procedure. Fill out the request and we’ll receive your information directly on our WhatsApp.',
    'Lunes a viernes': 'Monday to Friday',
    '9:00 a 18:00': '9:00 a.m. to 6:00 p.m.',
    'Lunes a viernes, 9:00 a 18:00': 'Monday to Friday, 9:00 a.m. to 6:00 p.m.',
    'Solicitud de servicio': 'Service request',
    'Fecha:': 'Date:',
    'Su nombre': 'Your name',
    '¿Con qué le ayudamos?': 'How can we help you?',
    'Crédito PyME': 'SME loan',
    'Crédito hipotecario': 'Mortgage loan',
    'Crédito para exportar o importar': 'Export or import financing',
    'Abrir una empresa': 'Start a company',
    'Propiedad intestada': 'Property without a will',
    'Trámite ante SAT o IMSS': 'SAT or IMSS procedure',
    'Comercio exterior': 'Foreign trade',
    'Multas': 'Fines',
    'Otro': 'Other',
    'Especificar qué servicio o asunto necesita atender para darle la atención pertinente': 'Tell us which service or matter you need help with so we can assist you properly',
    'Ej. Mi papá dejó una casa en Guadalupe sin testamento y queremos venderla.': 'E.g. My father left a house in Guadalupe without a will and we want to sell it.',
    'Enviar por WhatsApp': 'Send via WhatsApp',
    'Se abre WhatsApp con su mensaje listo. Contestamos en horario de oficina. Consulte nuestro': 'WhatsApp opens with your message ready. We reply during business hours. See our',
    'aviso de privacidad': 'privacy notice',
    'Aviso de privacidad': 'Privacy Notice',
    'RECIBIDO': 'RECEIVED',
    'Escriba su nombre para saber cómo dirigirnos a usted.': 'Please enter your name so we know how to address you.',
    'Especifique qué servicio o asunto necesita atender.': 'Please tell us which service or matter you need help with.',
    'Hola, soy {nombre}. Necesito ayuda con {area}.': 'Hello, my name is {nombre}. I need help with {area}.',
    'un crédito PyME': 'an SME loan',
    'un crédito hipotecario': 'a mortgage loan',
    'un crédito para exportar o importar': 'export or import financing',
    'la compra o venta de una empresa': 'buying or selling a company',
    'abrir una empresa': 'starting a company',
    'una propiedad intestada': 'a property without a will',
    'la administración de una propiedad': 'managing a property',
    'un trámite ante SAT o IMSS': 'a SAT or IMSS procedure',
    'licencias y permisos': 'licenses and permits',
    'comercio exterior': 'foreign trade',
    'una multa': 'a fine',
    'otro asunto': 'another matter',
    'Lo más reciente en temas fiscales, legales y gubernamentales. Se actualiza todos los días.': 'The latest on tax, legal and government matters. Updated every day.',
    'Lo más reciente en temas fiscales, legales y gubernamentales en México, reunido cada mañana de medios nacionales.': 'The latest on tax, legal and government matters in Mexico, gathered every morning from national media.',
    'Ver todas las noticias': 'See all news',
    'Noticias anteriores': 'Previous news',
    'Más noticias': 'More news',
    'Indicadores económicos': 'Economic indicators',
    'Tipo de cambio': 'Exchange rates',
    'Dólar': 'US dollar',
    'Euro': 'Euro',
    'Dólar canadiense': 'Canadian dollar',
    'Yuan chino': 'Chinese yuan',
    'Peso mexicano': 'Mexican peso',
    'Indicadores': 'Indicators',
    'TIIE 28 días': 'TIIE 28-day rate',
    'Oro y criptomonedas': 'Gold and cryptocurrencies',
    'Oro (onza)': 'Gold (ounce)',
    'ORO': 'XAU',
    'Calculadora de divisas': 'Currency converter',
    'Cantidad': 'Amount',
    'De': 'From',
    'A': 'To',
    'Invertir monedas': 'Swap currencies',
    'Valores en pesos mexicanos. Oro y cripto: variación en 24 horas. Fuentes: DOF, Banco Central Europeo, CoinGecko.': 'Values in Mexican pesos. Gold and crypto: 24-hour change. Sources: DOF (Mexico’s Official Gazette), European Central Bank, CoinGecko.',
    'Escribir por WhatsApp': 'Message us on WhatsApp',
    'WhatsApp y teléfono': 'WhatsApp and phone',
    'Correo': 'Email',
    'Horario': 'Business hours',
    'Ciudad': 'City',
    'Monterrey, Nuevo León': 'Monterrey, Nuevo León, Mexico',
    'Consultoría financiera, bienes raíces y trámites ·': 'Financial consulting, real estate and government procedures ·',
    'Abrir chat en vivo': 'Open live chat',
    'Cerrar chat': 'Close chat',
    'Cerrar': 'Close',
    'CFAIP, inicio': 'CFAIP, home',
    'Principal': 'Main',
    'Logotipo de CFAIP': 'CFAIP logo',
    'Escriba su mensaje': 'Type your message',
    'Escriba su mensaje…': 'Type your message…',
    'Enviar': 'Send',
    'En línea · le contestamos en minutos': 'Online · we reply within minutes',
    'Fuera de horario · le contestamos a primera hora': 'After hours · we’ll reply first thing in the morning',
    'Escribiendo…': 'Typing…',
    '¡Hola! 👋 Somos CFAIP, Consultor Financiero.': 'Hello! 👋 We are CFAIP, Financial Consulting.',
    'Ahorita estamos fuera de horario, pero déjenos su mensaje y le contestamos a primera hora.': 'We’re currently outside business hours, but leave us a message and we’ll reply first thing in the morning.',
    '¿Con qué le podemos ayudar?': 'How can we help you?',
    'Muy bien. Cuéntenos su caso en pocas palabras y díganos su nombre, y un asesor lo revisa.': 'Great. Tell us about your case in a few words and your name, and an advisor will review it.',
    '¡Gracias! Para que un asesor le conteste directo, toque el botón y se abre WhatsApp con su mensaje ya escrito.': 'Thank you! To get a direct reply from an advisor, tap the button and WhatsApp will open with your message already written.',
    'Continuar en WhatsApp': 'Continue on WhatsApp',
    'Hola, escribo desde la página. Necesito ayuda con {tema}.': 'Hello, I’m writing from your website. I need help with {tema}.',
    'Hola, escribo desde la página.': 'Hello, I’m writing from your website.',
    'Hola, me interesa el servicio de {titulo} ({area}).': 'Hello, I’m interested in the service {titulo} ({area}).',
    'Identificador': 'Reference',
    '← Volver al inicio': '← Back to home',
    'Volver': 'Back',
    'a la página principal': 'to the home page',
    'Todas': 'All',
    'Fiscal': 'Tax',
    'Legal': 'Legal',
    'Gobierno': 'Government',
    'General': 'General',
    'Buscar noticias': 'Search news',
    'Buscar': 'Search',
    'Filtrar por tema': 'Filter by topic',
    'Publicaciones recientes': 'Recent posts',
    'Continuar leyendo ›': 'Read more ›',
    'No hay noticias con esa búsqueda.': 'No news match that search.',
    'Las noticias se cargan cada mañana. Vuelva a consultar en unas horas.': 'News is loaded every morning. Please check back in a few hours.',
    'Actualización diaria': 'Updated daily',
    'Actualizado el {fecha}': 'Updated on {fecha}',
    'Fuentes oficiales': 'Official sources',
    'Noticias fiscales del Instituto Mexicano de Contadores Públicos': 'Tax news from the Mexican Institute of Public Accountants',
    'Suprema Corte de Justicia': 'Supreme Court of Justice',
    'Comunicados de prensa de la SCJN': 'Press releases from Mexico’s Supreme Court',
    'Gobierno de Nuevo León': 'Government of Nuevo León',
    'Boletines y noticias del Gobierno del Estado': 'Bulletins and news from the State Government',
    'Diario Oficial de la Federación': 'Official Gazette of the Federation (DOF)',
    'Publicaciones oficiales y tipo de cambio': 'Official publications and exchange rate',
    'Cada nota abre en el sitio del medio que la publicó. CFAIP no es autor de estas notas.': 'Each story opens on the website of the outlet that published it. CFAIP is not the author of these stories. News is shown in its original language (Spanish).',

    'Especialista en soluciones financieras': 'Financial solutions specialist',
    'Créditos PYMES y personales': 'SME and personal loans',
    'Te ayudamos a encontrar el financiamiento que necesitas, conectándote con alternativas que se ajusten a las necesidades y objetivos de tu proyecto.': 'We help you find the financing you need, connecting you with options that fit your project’s needs and goals.',
    'Identificación oficial (INE) y CURP': 'Official ID (INE) and CURP',
    'Comprobante de domicilio reciente': 'Recent proof of address',
    'Constancia de situación fiscal (RFC)': 'Tax status certificate (RFC)',
    'Estados de cuenta bancarios de los últimos 12 meses': 'Bank statements for the last 12 months',
    'Declaraciones y estados financieros': 'Tax returns and financial statements',
    'Acta constitutiva y poderes, si es persona moral': 'Articles of incorporation and powers of attorney, for companies',
    'Apoyo gubernamental': 'Government support programs',
    'Te ayudamos a identificar oportunidades de apoyo gubernamental y financiamiento, orientándote durante el proceso para acceder a los recursos disponibles.\n\nAsimismo, brindamos apoyo en la gestión de trámites y procesos administrativos, contribuyendo a agilizar los procedimientos burocráticos y simplificar los procesos ante las instituciones correspondientes.': 'We help you identify government support and financing opportunities, guiding you through the process to access the available resources.\n\nWe also help you manage procedures and administrative processes, speeding up paperwork and simplifying the process with the relevant institutions.',
    'Identificación oficial y CURP del representante': 'Official ID and CURP of the representative',
    'Constancia de situación fiscal': 'Tax status certificate',
    'Comprobante de domicilio del negocio': 'Proof of business address',
    'Descripción del proyecto o del uso del apoyo': 'Description of the project or how the support will be used',
    'Estados de cuenta de los últimos 12 meses': 'Statements for the last 12 months',
    'Créditos para exportadores e importadores': 'Financing for exporters and importers',
    'Asesoramos y gestionamos alternativas de financiamiento para empresas de comercio internacional. Te ayudamos a impulsar tus operaciones de importación y exportación, fortalecer tu capital de trabajo y lograr tu expansión comercial con soluciones a la medida de tu negocio.': 'We advise on and arrange financing options for international trade companies. We help you boost your import and export operations, strengthen your working capital and expand your business with solutions tailored to you.',
    'Soluciones que gestionamos': 'Solutions we arrange',
    'Créditos para Capital de Trabajo y Equipamiento': 'Working capital and equipment loans',
    'Gestionar líneas de crédito como el programa Crédito PyMEx de Bancomext (hasta 3 millones de dólares) o financiamiento empresarial mayor (más de 3 millones de dólares).': 'Arranging credit lines such as Bancomext’s Crédito PyMEx program (up to 3 million US dollars) or larger business financing (over 3 million US dollars).',
    'Factoraje Nacional e Internacional': 'Domestic and international factoring',
    'Adelanta el cobro de tus facturas emitidas y obtén liquidez inmediata para mantener tu operación en movimiento.': 'Get paid early on your issued invoices and obtain immediate liquidity to keep your operation moving.',
    'Cartas de crédito': 'Letters of credit',
    'Créditos hipotecarios': 'Mortgage loans',
    'Ofrecemos alternativas de financiamiento para la adquisición, construcción o remodelación de bienes inmuebles, brindando asesoría y acompañamiento durante el proceso para encontrar opciones acordes a las necesidades y posibilidades de cada cliente.': 'We offer financing options to buy, build or remodel real estate, with advice and support throughout the process to find options that suit each client’s needs and means.',
    'Identificación oficial y CURP': 'Official ID and CURP',
    'Comprobante de domicilio': 'Proof of address',
    'Comprobantes de ingresos (recibos de nómina o estados de cuenta)': 'Proof of income (pay stubs or bank statements)',
    'Datos de la propiedad que quiere comprar': 'Details of the property you want to buy',
    'Compra y venta de empresas': 'Buying and selling companies',
    'Compra y venta de empresas (con y sin activos)': 'Buying and selling companies (with or without assets)',
    'S.A. de C.V., S. de R.L., S.A.P.I., etc., con distintas antigüedades, objetos sociales amplios y regímenes fiscales.': 'S.A. de C.V., S. de R.L., S.A.P.I. and other Mexican company types, with different ages, broad corporate purposes and tax regimes.',
    'Auditoría de "Empresa Limpia" (Due Diligence Express)': '"Clean Company" audit (Express Due Diligence)',
    'Verificación exhaustiva de que la sociedad no tiene deudas, juicios laborales, créditos fiscales ante el SAT/IMSS/INFONAVIT, ni antecedentes en listas negras (Art. 69-B del CFF).': 'Thorough verification that the company has no debts, labor lawsuits, tax liabilities with SAT/IMSS/INFONAVIT, or blacklist records (Art. 69-B of the Federal Tax Code).',
    'Gestión de entrega de documentación corporativa': 'Handover of corporate documents',
    'Entrega de testimonio notarial original, boleta de inscripción en el Registro Público de Comercio (RPC), Constancia de Situación Fiscal, e.firma vigente, libros corporativos y sellos.': 'Delivery of the original notarized deed, Public Registry of Commerce (RPC) registration slip, tax status certificate, valid e.firma, corporate books and seals.',
    'Compra': 'Buy',
    'Venta': 'Sell',
    'Apertura de empresas': 'Company formation',
    'Asesoría y gestión de trámites para la creación y formalización de nuevos negocios.': 'Advice and paperwork management to create and formalize new businesses.',
    'Identificación oficial y CURP de los socios': 'Official ID and CURP of the partners',
    'Constancia de situación fiscal de los socios': 'Tax status certificate of the partners',
    'Comprobante del domicilio donde operará el negocio': 'Proof of address where the business will operate',
    'Giro o actividad del negocio': 'Line of business or activity',
    'Nombre propuesto para la empresa': 'Proposed company name',
    'Recuperación de e.firma': 'e.firma recovery',
    'Apoyo en los procesos de recuperación y renovación de la firma electrónica ante el SAT.': 'Help recovering and renewing your electronic signature (e.firma) with the SAT.',
    'Trámites en dependencias': 'Government procedures',
    'CFE': 'CFE (electricity)',
    'Especificar qué servicio o asunto necesita atender para darle la atención pertinente.': 'Tell us which service or matter you need help with so we can assist you properly.',
    'Agua y Drenaje': 'Water and sewer (Agua y Drenaje)',
    'SAT': 'SAT (tax authority)',
    'Ofrecemos asesoría y gestión de trámites ante el Servicio de Administración Tributaria (SAT), incluyendo renovación de e.firma, trámite de e.firma para personas morales por primera vez, cambios de domicilio fiscal, verificaciones de domicilio, actualización de datos fiscales, constancias de situación fiscal y aclaraciones administrativas.\n\nBrindamos acompañamiento y gestión remota en los trámites que lo permiten, facilitando los procesos.': 'We offer advice and handle procedures with Mexico’s Tax Administration Service (SAT), including e.firma renewal, first-time e.firma for companies, tax address changes, address verifications, tax data updates, tax status certificates and administrative clarifications.\n\nWe provide remote support and handling for procedures that allow it, making the process easier.',
    'Cuentas bloqueadas (Especificar motivo y por qué autoridad tiene el bloqueo)': 'Frozen accounts (tell us the reason and which authority froze it)',
    'Nómina e IMSS': 'Payroll and IMSS',
    'Desarrollo Urbano, Catastro, Registro Público y Notarías': 'Urban development, land registry, public registry and notaries',
    'Nuestros servicios incluyen regularización de propiedades, gestión de permisos y licencias, actualización de información catastral, inscripciones registrales, certificados, escrituras, trámites notariales y seguimiento de procesos administrativos y legales, facilitando la gestión y agilización de cada procedimiento.': 'Our services include property regularization, permits and licenses, cadastral record updates, registry filings, certificates, deeds, notarial procedures and follow-up on administrative and legal processes, making each procedure easier and faster.',
    'Escritura de la propiedad': 'Property deed',
    'Expediente catastral o recibo de predial': 'Cadastral file or property tax receipt',
    'Identificación del propietario': 'Owner’s ID',
    'Planos (si el trámite lo requiere)': 'Plans (if the procedure requires them)',
    'Registro de obras': 'Construction registration',
    'Ofrecemos asesoría y gestión de trámites para el registro y regularización de obras ante las dependencias correspondientes, incluyendo licencias de construcción, permisos, manifestaciones de obra, registros, actualizaciones y seguimiento administrativo, facilitando el cumplimiento de los requisitos legales y normativos aplicables.': 'We offer advice and handle procedures to register and regularize construction projects with the relevant agencies, including building licenses, permits, construction filings, registrations, updates and administrative follow-up, making it easier to meet the applicable legal and regulatory requirements.',
    'Licencia de construcción': 'Building license',
    'Planos autorizados': 'Approved plans',
    'Datos del perito responsable': 'Details of the responsible licensed expert',
    'Multas en cualquier dependencia': 'Fines from any agency',
    'Brindamos asesoría y gestión para la revisión, aclaración e impugnación de multas ante diversas dependencias gubernamentales. Analizamos cada caso para identificar alternativas de solución, posibles reducciones, convenios de pago o procedimientos administrativos, dando seguimiento hasta su resolución conforme a la normativa aplicable.': 'We offer advice and handling to review, clarify and challenge fines before various government agencies. We analyze each case to find solutions, possible reductions, payment agreements or administrative procedures, following up until it is resolved under the applicable rules.',
    'La boleta o el oficio de la multa': 'The fine ticket or official notice',
    'Identificación oficial': 'Official ID',
    'Cualquier documento relacionado con el caso': 'Any document related to the case',
    'Licencias y permisos': 'Licenses and permits',
    'Desarrollo urbano e inmobiliario': 'Urban and real estate development',
    'Comercio y establecimientos': 'Businesses and commercial premises',
    'Medio ambiente': 'Environment',
    'Permisos estatales y federales': 'State and federal permits',
    'Asesoría en comercio exterior': 'Foreign trade advisory',
    'Operaciones virtuales': 'Virtual operations',
    'Asesoría y gestión en operaciones virtuales de comercio exterior.': 'Advice and handling of virtual foreign trade operations.',
    'Operaciones especiales': 'Special operations',
    'Asesoría y gestión en operaciones especiales de comercio exterior.': 'Advice and handling of special foreign trade operations.',
    'Aéreo': 'Air',
    'Asesoría y gestión en operaciones de comercio exterior por vía aérea.': 'Advice and handling of foreign trade operations by air.',
    'Terrestre': 'Land',
    'Asesoría y gestión en operaciones de comercio exterior por vía terrestre.': 'Advice and handling of foreign trade operations by land.',
    'Marítimo': 'Sea',
    'Asesoría y gestión en operaciones de comercio exterior por vía marítima.': 'Advice and handling of foreign trade operations by sea.',
    'Resolución de retención de mercancía': 'Release of detained goods',
    'Asesoría y gestión ante la autoridad aduanera para resolver la retención de mercancía.': 'Advice and handling before customs authorities to resolve detained goods.',
    'Resolución de PAMAs y embargos': 'Resolution of PAMAs and seizures',
    'Asesoría y gestión en Procedimientos Administrativos en Materia Aduanera (PAMA) y embargos.': 'Advice and handling of Customs Administrative Proceedings (PAMA) and seizures.',
    'Bienes raíces': 'Real estate',
    'Intestados': 'Estates without a will',
    'Apoyamos en la revisión de documentos y realizamos trámites legales, notariales y ante RPP.': 'We help review documents and handle legal, notarial and Public Property Registry (RPP) procedures.',
    'Compramos tu propiedad intestada': 'We buy your property without a will',
    'Hola, quiero vender una propiedad intestada. Mi situación es: ': 'Hello, I want to sell a property without a will. My situation is: ',
    'Regularizamos tus escrituras': 'We regularize your deeds',
    'Hola, quiero regularizar mis escrituras. Mi situación es: ': 'Hello, I want to regularize my deeds. My situation is: ',
    'Administración de propiedades': 'Property management',
    'Nos encargamos de la administración completa de tus inmuebles: plazas, locales comerciales, edificios, casas y propiedades en renta.': 'We take care of the full management of your properties: shopping centers, retail spaces, buildings, houses and rental properties.',
    'Pago de impuestos': 'Tax payments',
    'Ofrecemos asesoría y gestión en el cumplimiento de obligaciones fiscales, incluyendo cálculo, revisión y gestión de pagos de impuestos federales, estatales y municipales, así como seguimiento de adeudos, regularizaciones y aclaraciones ante las autoridades correspondientes, facilitando los procesos administrativos y contribuyendo al cumplimiento oportuno de sus obligaciones tributarias.': 'We offer advice and handling to meet tax obligations, including calculating, reviewing and paying federal, state and municipal taxes, as well as following up on outstanding balances, regularizations and clarifications with the relevant authorities, making administrative processes easier and helping you meet your tax obligations on time.',

    'Última actualización: 24 de noviembre de 2026': 'Last updated: November 24, 2026. This English translation is provided for convenience only; in case of any discrepancy, the Spanish version prevails.',
    'En cumplimiento de la Ley Federal de Protección de Datos Personales en Posesión de los Particulares y demás disposiciones aplicables, CFAIP pone a su disposición el presente Aviso de Privacidad, mediante el cual informa sobre la obtención, uso, almacenamiento, tratamiento y protección de los datos personales de sus clientes y usuarios.': 'In compliance with Mexico’s Federal Law on the Protection of Personal Data Held by Private Parties and other applicable provisions, CFAIP provides this Privacy Notice, which explains how the personal data of its clients and users is collected, used, stored, processed and protected.',
    '1. Responsable del tratamiento de sus datos personales': '1. Party responsible for your personal data',
    'Consultor Financiero, Análisis, Investigación y Proyectos, quien opera comercialmente bajo el nombre de CFAIP, con domicilio en Monterrey, Nuevo León, es responsable del tratamiento y protección de los datos personales que usted proporcione.': 'Consultor Financiero, Análisis, Investigación y Proyectos, which operates commercially as CFAIP, located in Monterrey, Nuevo León, is responsible for processing and protecting the personal data you provide.',
    'Para cualquier consulta, aclaración o solicitud relacionada con el tratamiento de sus datos personales, puede comunicarse a través del siguiente correo electrónico:': 'For any question, clarification or request about the processing of your personal data, you can contact us at the following email address:',
    'Correo electrónico:': 'Email:',
    '2. Datos personales que podemos recabar': '2. Personal data we may collect',
    'Dependiendo del servicio solicitado y de la naturaleza del trámite o gestión correspondiente, podremos recabar las siguientes categorías de datos personales:': 'Depending on the service requested and the nature of the procedure, we may collect the following categories of personal data:',
    'a) Datos de identificación y contacto:': 'a) Identification and contact data:',
    'Nombre completo.': 'Full name.',
    'Número telefónico.': 'Phone number.',
    'Correo electrónico.': 'Email address.',
    'Domicilio particular o fiscal.': 'Home or tax address.',
    'CURP y RFC.': 'CURP and RFC (Mexican population and tax IDs).',
    'Identificación oficial.': 'Official ID.',
    'b) Datos relacionados con el servicio solicitado:': 'b) Data related to the requested service:',
    'Información proporcionada sobre su solicitud o situación particular.': 'Information you provide about your request or situation.',
    'Documentación necesaria para realizar los trámites o gestiones correspondientes.': 'Documents needed to carry out the corresponding procedures.',
    'Actas, escrituras, comprobantes de domicilio, recibos, constancias y requerimientos emitidos por autoridades o dependencias.': 'Certificates, deeds, proof of address, receipts, records and requests issued by authorities or agencies.',
    'c) Datos patrimoniales y financieros:': 'c) Asset and financial data:',
    'Información sobre ingresos y capacidad económica.': 'Information about income and financial capacity.',
    'Estados de cuenta.': 'Account statements.',
    'Información sobre bienes muebles e inmuebles.': 'Information about personal and real property.',
    'Obligaciones financieras, deudas y créditos.': 'Financial obligations, debts and loans.',
    'Documentación relacionada con solicitudes de financiamiento u operaciones inmobiliarias.': 'Documents related to financing applications or real estate transactions.',
    'Estos últimos datos únicamente serán recabados cuando resulten necesarios para la prestación del servicio solicitado y previo cumplimiento de los requisitos legales aplicables en materia de consentimiento.': 'This last category will only be collected when necessary to provide the requested service and after meeting the applicable legal consent requirements.',
    'CFAIP no solicita de manera ordinaria datos personales sensibles. En caso de que algún documento proporcionado los contenga, su tratamiento se limitará estrictamente a lo necesario para atender el servicio correspondiente, observando las disposiciones legales aplicables.': 'CFAIP does not ordinarily request sensitive personal data. If a document you provide contains such data, its processing will be strictly limited to what is necessary for the corresponding service, in accordance with the applicable law.',
    '3. Finalidades del tratamiento de los datos personales': '3. Purposes of processing personal data',
    'Los datos personales que nos proporcione serán utilizados para las siguientes finalidades:': 'The personal data you provide will be used for the following purposes:',
    'A. Finalidades primarias (necesarias para la prestación de nuestros servicios):': 'A. Primary purposes (necessary to provide our services):',
    'Atender, analizar y dar seguimiento a sus solicitudes de información.': 'Respond to, analyze and follow up on your information requests.',
    'Proporcionar asesoría, orientación y cotizaciones.': 'Provide advice, guidance and quotes.',
    'Integrar expedientes y documentación necesaria para la prestación de los servicios contratados.': 'Compile the files and documents needed to provide the contracted services.',
    'Realizar gestiones y trámites ante dependencias gubernamentales y organismos públicos o privados.': 'Carry out procedures before government agencies and public or private organizations.',
    'Brindar servicios de consultoría financiera, análisis, investigación y proyectos.': 'Provide financial consulting, analysis, research and project services.',
    'Apoyar en la gestión de créditos y financiamientos.': 'Assist in arranging loans and financing.',
    'Participar en operaciones de compraventa y administración inmobiliaria.': 'Take part in real estate purchase, sale and management transactions.',
    'Mantener comunicación con el cliente respecto al avance y resultado de sus solicitudes.': 'Keep the client informed about the progress and outcome of their requests.',
    'Cumplir con obligaciones legales, administrativas y fiscales.': 'Comply with legal, administrative and tax obligations.',
    'B. Finalidades secundarias (no necesarias para la prestación del servicio):': 'B. Secondary purposes (not necessary to provide the service):',
    'Enviar información sobre servicios, promociones y nuevas soluciones ofrecidas por CFAIP.': 'Send information about services, promotions and new solutions offered by CFAIP.',
    'Realizar encuestas de satisfacción y conocer la opinión de nuestros clientes.': 'Conduct satisfaction surveys and learn our clients’ opinions.',
    'Elaborar estadísticas internas para mejorar la calidad de nuestros servicios.': 'Prepare internal statistics to improve the quality of our services.',
    'Si no desea que sus datos personales sean utilizados para las finalidades secundarias, podrá manifestarlo enviando una solicitud al correo electrónico señalado en este aviso. Su negativa no afectará la prestación de los servicios contratados.': 'If you do not want your personal data used for the secondary purposes, you can tell us by sending a request to the email address in this notice. Your refusal will not affect the services you contracted.',
    '4. Tratamiento de datos patrimoniales y financieros': '4. Processing of asset and financial data',
    'Cuando la naturaleza del servicio requiera el tratamiento de datos patrimoniales o financieros, CFAIP solicitará previamente el consentimiento expreso de su titular, mediante los mecanismos físicos o electrónicos correspondientes, conforme a la legislación aplicable.': 'When the nature of the service requires processing asset or financial data, CFAIP will first request the express consent of the data owner, through the corresponding physical or electronic means, in accordance with the applicable law.',
    'El tratamiento de esta información se limitará a las finalidades para las cuales fue proporcionada.': 'This information will only be processed for the purposes for which it was provided.',
    '5. Transferencia de datos personales': '5. Transfer of personal data',
    'CFAIP podrá compartir o transferir datos personales únicamente cuando resulte necesario para la prestación de los servicios solicitados, el cumplimiento de obligaciones legales o alguno de los supuestos permitidos por la legislación aplicable.': 'CFAIP may share or transfer personal data only when necessary to provide the requested services, to comply with legal obligations, or in any of the cases allowed by the applicable law.',
    'Entre los posibles destinatarios se encuentran:': 'Possible recipients include:',
    'Dependencias y entidades gubernamentales, como el SAT, IMSS, Catastro, Registro Público de la Propiedad y Control Vehicular.': 'Government agencies and entities, such as the SAT, IMSS, the Land Registry, the Public Property Registry and Vehicle Control.',
    'Notarías públicas y profesionales que intervengan en operaciones inmobiliarias, patrimoniales o sucesorias.': 'Notaries public and professionals involved in real estate, asset or inheritance transactions.',
    'Instituciones financieras y otorgantes de crédito, cuando el cliente solicite servicios relacionados con financiamiento.': 'Financial institutions and lenders, when the client requests financing-related services.',
    'Autoridades competentes cuando exista un requerimiento legal debidamente fundado.': 'Competent authorities when there is a duly grounded legal request.',
    'Cuando la legislación lo requiera, se solicitará previamente el consentimiento correspondiente para realizar dichas transferencias.': 'When required by law, the corresponding consent will be requested beforehand to make such transfers.',
    'CFAIP no vende, comercializa ni renta bases de datos personales a terceros.': 'CFAIP does not sell, trade or rent personal databases to third parties.',
    '6. Protección y confidencialidad de la información': '6. Protection and confidentiality of information',
    'CFAIP adopta medidas administrativas, técnicas y físicas razonables para proteger los datos personales contra daño, pérdida, alteración, destrucción, uso, acceso o tratamiento no autorizado.': 'CFAIP takes reasonable administrative, technical and physical measures to protect personal data against damage, loss, alteration, destruction, and unauthorized use, access or processing.',
    'Asimismo, mantiene el compromiso de utilizar la información proporcionada exclusivamente para las finalidades establecidas en este Aviso de Privacidad y de procurar su confidencialidad.': 'It is also committed to using the information provided only for the purposes set out in this Privacy Notice and to keeping it confidential.',
    '7. Derechos ARCO': '7. ARCO rights',
    'Como titular de sus datos personales, usted tiene derecho a ejercer en cualquier momento los siguientes derechos:': 'As the owner of your personal data, you have the right to exercise the following rights at any time:',
    'Acceso:': 'Access:',
    'conocer qué datos personales tenemos y cómo son utilizados.': 'know what personal data we hold and how it is used.',
    'Rectificación:': 'Rectification:',
    'solicitar la corrección de información incorrecta, incompleta o desactualizada.': 'request the correction of incorrect, incomplete or outdated information.',
    'Cancelación:': 'Cancellation:',
    'solicitar la eliminación de sus datos personales cuando legalmente proceda.': 'request the deletion of your personal data when legally appropriate.',
    'Oposición:': 'Objection:',
    'oponerse al tratamiento de sus datos personales para determinadas finalidades, cuando legalmente proceda.': 'object to the processing of your personal data for certain purposes, when legally appropriate.',
    'También podrá solicitar la revocación del consentimiento otorgado o la limitación del uso y divulgación de sus datos personales, en los términos establecidos por la legislación aplicable.': 'You may also request to revoke the consent you gave or to limit the use and disclosure of your personal data, under the terms set by the applicable law.',
    'Para ejercer cualquiera de estos derechos, deberá enviar una solicitud al correo electrónico:': 'To exercise any of these rights, please send a request to the email address:',
    'La solicitud deberá incluir:': 'The request must include:',
    'Nombre completo del titular.': 'Full name of the data owner.',
    'Medio para recibir la respuesta.': 'How you want to receive the response.',
    'Documentos que acrediten su identidad o, en su caso, la representación legal correspondiente.': 'Documents proving your identity or, where applicable, legal representation.',
    'Descripción clara de los datos personales sobre los que desea ejercer sus derechos.': 'A clear description of the personal data the request is about.',
    'Derecho que desea ejercer y cualquier información adicional que facilite la localización de sus datos.': 'The right you wish to exercise and any additional information that helps locate your data.',
    'CFAIP atenderá las solicitudes conforme a los procedimientos y plazos establecidos en la legislación aplicable.': 'CFAIP will handle requests according to the procedures and deadlines set by the applicable law.',
    '8. Uso de tecnologías y navegación en el sitio web': '8. Use of technologies and browsing on the website',
    'El sitio web de CFAIP no utiliza cookies propias ni herramientas de rastreo publicitario, de acuerdo con su configuración actual.': 'Under its current configuration, the CFAIP website does not use its own cookies or advertising tracking tools.',
    'Sin embargo, algunas funcionalidades pueden utilizar servicios de terceros. Por ejemplo, las tipografías de Google Fonts pueden generar la transmisión de información técnica, incluida la dirección IP del visitante, a los servidores de Google.': 'However, some features may use third-party services. For example, Google Fonts typefaces may cause technical information, including the visitor’s IP address, to be sent to Google’s servers.',
    'Asimismo, el formulario denominado “Solicitud de servicio” no almacena directamente la información proporcionada en el sitio web; su función consiste en generar un mensaje que el usuario puede enviar voluntariamente desde su propia cuenta de WhatsApp.': 'Likewise, the “Service request” form does not store the information entered on the website; it only creates a message that the user may choose to send from their own WhatsApp account.',
    'El uso de WhatsApp está sujeto también a las políticas de privacidad y condiciones de servicio de dicha plataforma.': 'Use of WhatsApp is also subject to that platform’s privacy policy and terms of service.',
    '9. Conservación de los datos personales': '9. Retention of personal data',
    'Los datos personales serán conservados únicamente durante el tiempo necesario para cumplir con las finalidades descritas en este aviso y atender las obligaciones legales, administrativas, contractuales y fiscales correspondientes.': 'Personal data will be kept only for as long as necessary to fulfill the purposes described in this notice and to meet the corresponding legal, administrative, contractual and tax obligations.',
    'Una vez cumplidas dichas finalidades y cuando no exista una obligación legal de conservación, los datos serán eliminados o sujetos a los procedimientos correspondientes de bloqueo y supresión.': 'Once those purposes are fulfilled and there is no legal obligation to keep it, the data will be deleted or subject to the corresponding blocking and erasure procedures.',
    '10. Modificaciones al Aviso de Privacidad': '10. Changes to this Privacy Notice',
    'CFAIP se reserva el derecho de realizar modificaciones o actualizaciones al presente Aviso de Privacidad, derivadas de cambios legislativos, modificaciones en sus servicios o ajustes en sus políticas internas de tratamiento de datos personales.': 'CFAIP reserves the right to modify or update this Privacy Notice as a result of legal changes, changes to its services or adjustments to its internal personal data policies.',
    'Cualquier actualización será publicada en esta misma sección del sitio web, indicando la fecha de su última modificación.': 'Any update will be published in this same section of the website, showing the date of the last change.',
    '11. Contacto': '11. Contact',
    'Para cualquier duda, comentario o aclaración relacionada con este Aviso de Privacidad o con el tratamiento de sus datos personales, ponemos a su disposición los siguientes medios de contacto:': 'For any question, comment or clarification about this Privacy Notice or the processing of your personal data, you can reach us through:',
    'Sitio web: www.cfaipconsultoresyservicios.com': 'Website: www.cfaipconsultoresyservicios.com',
    'En CFAIP valoramos su confianza y asumimos el compromiso de proteger la información que nos proporciona.': 'At CFAIP we value your trust and are committed to protecting the information you share with us.'
  };

  var norm = function(s){ return String(s).replace(/\s+/g, ' ').trim(); };
  var llaves = {};
  Object.keys(D).forEach(function(k){ llaves[norm(k)] = D[k]; });
  var REGLAS = [
    [/^(\d+) servicios · Toque para ver$/, function(m){ return m[1] + ' services · Tap to view'; }],
    [/^(.+) \(([A-Z]{3})\)$/, function(m){ var n = llaves[m[1]]; return n === undefined ? null : n + ' (' + (llaves[m[2]] || m[2]) + ')'; }]
  ];
  window.T = function(s, v){
    var r = s;
    if (idioma === 'en') {
      var k = norm(s);
      if (llaves[k] !== undefined) r = llaves[k];
      else for (var i = 0; i < REGLAS.length; i++) {
        var m = k.match(REGLAS[i][0]);
        if (m) { var x = REGLAS[i][1](m); if (x !== null) { r = x; break; } }
      }
    }
    if (v) r = r.replace(/\{(\w+)\}/g, function(t, n){ return v[n] !== undefined ? v[n] : t; });
    return r;
  };

  function cambiar(){
    var otro = idioma === 'en' ? 'es' : 'en';
    try { localStorage.setItem('idioma', otro); } catch (e) {}
    var u = location.pathname + location.search.replace(/([?&])lang=(es|en)&?/, '$1').replace(/[?&]$/, '') + location.hash;
    if (u !== location.pathname + location.search + location.hash) { try { history.replaceState(null, '', u); } catch (e) {} }
    location.reload();
  }
  function botones(){
    document.querySelectorAll('[data-idioma]').forEach(function(b){
      b.textContent = idioma === 'en' ? 'ES' : 'EN';
      b.setAttribute('lang', idioma === 'en' ? 'es' : 'en');
      b.setAttribute('aria-label', idioma === 'en' ? 'Ver en español' : 'View in English');
      b.addEventListener('click', function(e){ e.preventDefault(); cambiar(); });
    });
  }

  if (idioma !== 'en') { document.addEventListener('DOMContentLoaded', botones); return; }

  var raiz = document.documentElement;
  raiz.lang = 'en';
  raiz.classList.add('traduciendo');
  var estilo = document.createElement('style');
  estilo.textContent = 'html.traduciendo body{visibility:hidden}';
  document.head.appendChild(estilo);
  var ATR = ['placeholder', 'aria-label', 'title', 'alt'];

  function atributo(e, a){
    var v = e.getAttribute(a);
    if (!v) return;
    var x = window.T(v);
    if (x !== norm(v) && x !== v) e.setAttribute(a, x);
  }
  function nodo(n){
    if (n.nodeType === 3) {
      var t = n.data;
      if (!/\S/.test(t)) return;
      var k = norm(t), x = window.T(k);
      if (x !== k) n.data = t.match(/^\s*/)[0] + x + t.match(/\s*$/)[0];
    } else if (n.nodeType === 1) {
      if (n.tagName === 'SCRIPT' || n.tagName === 'STYLE' || n.hasAttribute('data-idioma')) return;
      ATR.forEach(function(a){ atributo(n, a); });
      for (var c = n.firstChild; c; c = c.nextSibling) nodo(c);
    }
  }
  function listo(){
    document.title = window.T(document.title);
    var d = document.querySelector('meta[name="description"]');
    if (d) atributo(d, 'content');
    nodo(document.body);
    new MutationObserver(function(ms){
      ms.forEach(function(m){
        if (m.type === 'childList') m.addedNodes.forEach(nodo);
        else atributo(m.target, m.attributeName);
      });
    }).observe(document.body, {childList: true, subtree: true, attributes: true, attributeFilter: ATR});
    botones();
    raiz.classList.remove('traduciendo');
  }
  document.addEventListener('DOMContentLoaded', listo);
  setTimeout(function(){ raiz.classList.remove('traduciendo'); }, 2500);
})();
