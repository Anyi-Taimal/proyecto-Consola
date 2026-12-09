import usuarios.conexion as conexion

connect = conexion.conectar()
database = connect[0]
cursor = connect[1]

# Listar los registros calificados de la base de datos, solo los detalles.
class Menu:

    def listar(self):
        sql = """
            SELECT
                t.nombreTecnologo,
                rc.fechaInicioRC,
                rc.fechaFinRC,
                rc.fechaActAutU,
                rc.fechaActuAutD,
                rc.fecha_Renovacion
            FROM registro_calificado AS rc
            INNER JOIN programas AS o
                ON rc.id_RC = o.id_RC_FK
            INNER JOIN tecnologos AS t
                ON o.codigoTec_FK = t.codigo
        """

        cursor.execute(sql)
        resultado = cursor.fetchall()

        return resultado
        
        # Listar tecnólogos y el estado de sus dos autoevaluaciones
    def listarTecnologos(self):

        sql = """
            SELECT
            o.idOferta,
            t.nombreTecnologo,
            COALESCE(o.autoevaluacion1, 'Sin realizar'),
            COALESCE(o.autoevaluacion2, 'Sin realizar'),
            rc.id_RC,
            rc.fechaInicioRC,
            rc.fechaFinRC,
            rc.fechaActAutU,
            rc.fechaActuAutD
        FROM programas AS o
        INNER JOIN tecnologos AS t
            ON o.codigoTec_FK = t.codigo
        INNER JOIN registro_calificado AS rc
            ON o.id_RC_FK = rc.id_RC
        ORDER BY t.nombreTecnologo
        """

        cursor.execute(sql)
        resultado = cursor.fetchall()

        return resultado
    
        # Listar autoevaluaciones pendientes
    def listarAutoevaluacionesPendientes(self):

        sql ="""
            SELECT
                o.idOferta,
                t.nombreTecnologo,
                COALESCE(o.autoevaluacion1, 'Sin realizar'),
                COALESCE(o.autoevaluacion2, 'Sin realizar')
            FROM programas AS o
            INNER JOIN tecnologos AS t
                ON o.codigoTec_FK = t.codigo
            ORDER BY t.nombreTecnologo
        """

        cursor.execute(sql)
        resultado = cursor.fetchall()

        return resultado
    
    # Listar autoevaluaciones terminadas (Terminadas la asignacion de roles)
    
    def listarAutoevaluacionesTerminadas(self):

        sql = """
            SELECT
                a.idAutoevaluacion,
                a.idOferta_FK,
                t.nombreTecnologo,
                a.numeroAutoevaluacion
            FROM autoevaluaciones_regi AS a
            INNER JOIN programas AS p
                ON a.idOferta_FK = p.idOferta
            INNER JOIN tecnologos AS t
                ON p.codigoTec_FK = t.codigo
            WHERE a.estado = 'terminada'
                AND a.estadoProceso = 'Carga de evidencias'
            ORDER BY t.nombreTecnologo
        """

        cursor.execute(sql)
        resultado = cursor.fetchall()

        return resultado
    
    # Se listan las autoevaluaciones que están en proceso de calificación
    def listarAutoevaluacionesEnCalificacion(self):

        sql = """
            SELECT
                a.idAutoevaluacion,
                a.idOferta_FK,
                t.nombreTecnologo,
                a.numeroAutoevaluacion
            FROM autoevaluaciones_regi AS a
            INNER JOIN programas AS p
                ON a.idOferta_FK = p.idOferta
            INNER JOIN tecnologos AS t
                ON p.codigoTec_FK = t.codigo
            WHERE a.estado = 'terminada'
            AND a.estadoProceso = 'Calificación'
            ORDER BY t.nombreTecnologo
        """

        cursor.execute(sql)
        resultado = cursor.fetchall()

        return resultado
    
    
        # Listar las condiciones disponibles
    def listarCondiciones(self):

        sql = """
            SELECT
                idCondicion,
                nombreCondicion
            FROM condiciones
            ORDER BY nombreCondicion
        """

        cursor.execute(sql)
        resultado = cursor.fetchall()

        return resultado
    
            # Listar los ítems pendientes de una condición
    def listarItems(self, id_condicion, id_autoevaluacion):

        sql = """
            SELECT
                i.idItems,
                i.`descripción`
            FROM items AS i
            WHERE i.idCondicion_FK = %s
            AND NOT EXISTS (
                SELECT 1
                FROM asignacionusu AS a
                WHERE a.idItemsAsignados_FK = i.idItems
                AND a.idAutoevaluacion_FK = %s
            )
            ORDER BY i.idItems
        """

        cursor.execute(sql, (id_condicion, id_autoevaluacion))
        resultado = cursor.fetchall()

        return resultado    
    
    # Listar los ítems asignados a una autoevaluación
    def listarItemsAsignados(self, id_condicion, id_autoevaluacion):

        sql = """
            SELECT
                a.idAsignacionUSU,
                i.idItems,
                i.`descripción`
            FROM asignacionusu AS a
            INNER JOIN items AS i
                ON a.idItemsAsignados_FK = i.idItems
            WHERE i.idCondicion_FK = %s
            AND a.idAutoevaluacion_FK = %s
            ORDER BY i.idItems
        """

        cursor.execute(sql, (id_condicion, id_autoevaluacion))
        resultado = cursor.fetchall()

        return resultado
    
    # Listar los ítems asignados a una autoevaluación según el rol
    def listarItemsAsignadosPorRol(self, id_condicion, id_autoevaluacion, id_rol):

            sql = """
                SELECT
                    a.idAsignacionUSU,
                    i.idItems,
                    i.`descripción`
                FROM asignacionusu AS a
                INNER JOIN items AS i
                    ON a.idItemsAsignados_FK = i.idItems
                WHERE i.idCondicion_FK = %s
                AND a.idAutoevaluacion_FK = %s
                AND (
                    a.idRol1_FK = %s
                    OR a.idRol2_FK = %s
                    OR a.idRol3_FK = %s
                    OR a.idRol4_FK = %s
                )
                ORDER BY i.idItems
            """

            cursor.execute(sql, (
                id_condicion,
                id_autoevaluacion,
                id_rol,
                id_rol,
                id_rol,
                id_rol
            ))

            resultado = cursor.fetchall()

            return resultado
    
        # Consultar el progreso de una autoevaluación
    def progresoAutoevaluacion(self, id_autoevaluacion):

        sql = """
            SELECT
                (SELECT COUNT(*) FROM items) AS totalItems,
                (
                    SELECT COUNT(*)
                    FROM asignacionusu
                    WHERE idAutoevaluacion_FK = %s
                ) AS totalAsignados
        """

        cursor.execute(sql, (id_autoevaluacion,))
        resultado = cursor.fetchone()

        return resultado
    
        # Recuperar las fechas de una autoevaluación
    def obtenerFechasAutoevaluacion(self, id_autoevaluacion):

        sql = """
            SELECT fechaInicioEV, fechaFinEV
            FROM asignacionusu
            WHERE idAutoevaluacion_FK = %s
            ORDER BY idAsignacionUSU
            LIMIT 1
        """

        cursor.execute(sql, (id_autoevaluacion,))
        resultado = cursor.fetchone()

        return resultado
    
        # Finalizar una autoevaluación
    def finalizarAutoevaluacion(self, id_autoevaluacion, oferta, numero):

        progreso = self.progresoAutoevaluacion(id_autoevaluacion)

        total_items = progreso[0]
        items_asignados = progreso[1]

        if items_asignados != total_items or total_items != 42:
            raise ValueError(
                "No se puede finalizar. Deben asignarse los 42 ítems."
            )

        sql = """
            UPDATE autoevaluaciones_regi
            SET
                estado = 'terminada',
                estadoProceso = 'Carga de evidencias'
            WHERE idAutoevaluacion = %s
        """

        cursor.execute(sql, (id_autoevaluacion,))

        if numero == "Primera":
            sql = """
                UPDATE programas
                SET autoevaluacion1 = 'Realizada'
                WHERE idOferta = %s
            """

        elif numero == "Segunda":
            sql = """
                UPDATE programas
                SET autoevaluacion2 = 'Realizada'
                WHERE idOferta = %s
            """

        else:
            raise ValueError("Número de autoevaluación no válido.")

        cursor.execute(sql, (oferta,))
        database.commit()

        return True
    
        # Este codigo solo es temporal para seleccionar solo algunos roles de prueba
    def listarRoles(self):

        sql = """
            SELECT
                idRoles,
                nombreRol
            FROM roles
            WHERE nombreRol IN (%s, %s, %s, %s, %s, %s)
            ORDER BY nombreRol
        """

        cursor.execute(sql, (
            "Aprendiz",
            "Instructor",
            "Aseguramiento de calidad",
            "egresado",
            "líder etapa productiva",
            "subdirector"
        ))

        resultado = cursor.fetchall()

        return resultado
    
        # Buscar una autoevaluación de una oferta
    def buscarAutoevaluacion(self, oferta, numero):

        sql = """
            SELECT
                idAutoevaluacion,
                estado
            FROM autoevaluaciones_regi
            WHERE idOferta_FK = %s
            AND numeroAutoevaluacion = %s
        """

        cursor.execute(sql, (oferta, numero))
        resultado = cursor.fetchone()

        return resultado
    
        # Crear el registro de una autoevaluación
    def registrarAutoevaluacion(self, oferta, numero):

        sql = """
            INSERT INTO autoevaluaciones_regi (
                idOferta_FK,
                numeroAutoevaluacion,
                estado
            )
            VALUES (%s, %s, 'Pendiente')
        """

        cursor.execute(sql, (oferta, numero))
        database.commit()

        return cursor.lastrowid
    
            # Guardar una asignación dentro de una autoevaluación
    def guardarAsignacion(
        self,
        id_autoevaluacion,
        oferta,
        fecha_inicio,
        fecha_fin,
        item,
        roles,
        rol_evidencia
    ):

        sql = """
            INSERT INTO asignacionusu (
                idAutoevaluacion_FK,
                idOferta_FK,
                fechaInicioEV,
                fechaFinEV,
                idItemsAsignados_FK,
                idRol1_FK,
                idRol2_FK,
                idRol3_FK,
                idRol4_FK,
                idRol_Evidencia
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """

        valores = (
            id_autoevaluacion,
            oferta,
            fecha_inicio,
            fecha_fin,
            item,
            roles[0],
            roles[1],
            roles[2],
            roles[3],
            rol_evidencia
        )

        cursor.execute(sql, valores)
        database.commit()

        return cursor.lastrowid
    
    # Se guardan las evidencias de una asignación, si ya existen se actualizan, si no existen se crean.
    def guardarEvidencias(self, id_asignacion, id_usuario, documentos):

        try:
            sql = """
                SELECT
                    idEvidencia,
                    archivo1,
                    archivo2,
                    archivo3,
                    archivo4,
                    archivo5
                FROM evidencias
                WHERE idAsignacionUSU_FK = %s
                ORDER BY idEvidencia
                LIMIT 1
            """

            cursor.execute(sql, (id_asignacion,))
            evidencia = cursor.fetchone()

            if evidencia:

                id_evidencia = evidencia[0]
                archivos = list(evidencia[1:])

                for documento in documentos:

                    if documento is None:
                        continue

                    try:
                        posicion = archivos.index(None)
                    except ValueError:
                        raise Exception("Esta asignación ya tiene cinco evidencias.")

                    archivos[posicion] = documento

                sql = """
                    UPDATE evidencias
                    SET
                        idAsegurameinto_FK = %s,
                        archivo1 = %s,
                        archivo2 = %s,
                        archivo3 = %s,
                        archivo4 = %s,
                        archivo5 = %s
                    WHERE idEvidencia = %s
                """

                valores = (
                    id_usuario,
                    archivos[0],
                    archivos[1],
                    archivos[2],
                    archivos[3],
                    archivos[4],
                    id_evidencia
                )

                cursor.execute(sql, valores)

            else:

                archivos = documentos + [None] * (5 - len(documentos))

                if len(documentos) > 5:
                    raise Exception("Solo se permiten cinco evidencias por asignación.")

                sql = """
                    INSERT INTO evidencias (
                        idAsignacionUSU_FK,
                        idAsegurameinto_FK,
                        archivo1,
                        archivo2,
                        archivo3,
                        archivo4,
                        archivo5
                    )
                    VALUES (%s, %s, %s, %s, %s, %s, %s)
                """

                valores = (
                    id_asignacion,
                    id_usuario,
                    archivos[0],
                    archivos[1],
                    archivos[2],
                    archivos[3],
                    archivos[4]
                )

                cursor.execute(sql, valores)
                id_evidencia = cursor.lastrowid

            database.commit()
            return id_evidencia

        except Exception:
            database.rollback()
            raise
        
        # Se guarda la valoracion que da un solo usuario a su respectivo item.
    def guardarValoracionIndividual(
                self,
                id_asignacion,
                id_usuario,
                calificacion,
                observaciones
            ):

            sql = """
                INSERT INTO valoracionindividual (
                    idAsignacionUSU_FK,
                    idUsuario_FK,
                    calificacion,
                    observaciones
                )
                VALUES (%s, %s, %s, %s)
                ON DUPLICATE KEY UPDATE
                    calificacion = VALUES(calificacion),
                    observaciones = VALUES(observaciones)
            """

            valores = (
                id_asignacion,
                id_usuario,
                calificacion,
                observaciones
            )

            cursor.execute(sql, valores)
            database.commit()

            return cursor.rowcount
    
    def listarItemsParaCalificar(self, id_autoevaluacion, id_rol):

        sql = """
            SELECT
                a.idAsignacionUSU,
                c.nombreCondicion,
                i.idItems,
                i.`descripción`,
                e.archivo1,
                e.archivo2,
                e.archivo3,
                e.archivo4,
                e.archivo5
            FROM asignacionusu AS a
            INNER JOIN items AS i
                ON a.idItemsAsignados_FK = i.idItems
            INNER JOIN condiciones AS c
                ON i.idCondicion_FK = c.idCondicion
            INNER JOIN evidencias AS e
                ON a.idAsignacionUSU = e.idAsignacionUSU_FK
            WHERE a.idAutoevaluacion_FK = %s
            AND (
                a.idRol1_FK = %s
                OR a.idRol2_FK = %s
                OR a.idRol3_FK = %s
                OR a.idRol4_FK = %s
            )
            ORDER BY c.nombreCondicion, i.idItems
        """

        cursor.execute(sql, (
            id_autoevaluacion,
            id_rol,
            id_rol,
            id_rol,
            id_rol
        ))

        resultado = cursor.fetchall()

        return resultado
    
    def listarEvidencias(self, id_autoevaluacion):

        sql = """
            SELECT
                c.nombreCondicion,
                i.idItems,
                i.`descripción`,
                e.archivo1,
                e.archivo2,
                e.archivo3,
                e.archivo4,
                e.archivo5
            FROM asignacionusu AS a
            INNER JOIN items AS i
                ON a.idItemsAsignados_FK = i.idItems
            INNER JOIN condiciones AS c
                ON i.idCondicion_FK = c.idCondicion
            LEFT JOIN evidencias AS e
                ON a.idAsignacionUSU = e.idAsignacionUSU_FK
            WHERE a.idAutoevaluacion_FK = %s
            ORDER BY c.nombreCondicion, i.idItems
        """

        cursor.execute(sql, (id_autoevaluacion,))
        resultado = cursor.fetchall()

        return resultado
    
    def listarAutoevaluacionesParaCalificar(self, id_rol):

        sql = """
            SELECT DISTINCT
                a.idAutoevaluacion,
                a.idOferta_FK,
                t.nombreTecnologo,
                a.numeroAutoevaluacion
            FROM autoevaluaciones_regi AS a

            INNER JOIN programas AS p
                ON a.idOferta_FK = p.idOferta

            INNER JOIN tecnologos AS t
                ON p.codigoTec_FK = t.codigo

            INNER JOIN asignacionusu AS au
                ON a.idAutoevaluacion = au.idAutoevaluacion_FK

            WHERE a.estado = 'terminada'
            AND a.estadoProceso = 'Calificación'
            AND (
                au.idRol1_FK = %s
                OR au.idRol2_FK = %s
                OR au.idRol3_FK = %s
                OR au.idRol4_FK = %s
            )

            ORDER BY t.nombreTecnologo
        """

        cursor.execute(sql, (id_rol, id_rol, id_rol, id_rol))
        resultado = cursor.fetchall()

        return resultado
    
    def listarAutoevaluacionesParaSubirEvidencias(self):

        sql = """
            SELECT
                a.idAutoevaluacion,
                a.idOferta_FK,
                t.nombreTecnologo,
                a.numeroAutoevaluacion
            FROM autoevaluaciones_regi AS a
            INNER JOIN programas AS p
                ON a.idOferta_FK = p.idOferta
            INNER JOIN tecnologos AS t
                ON p.codigoTec_FK = t.codigo
            WHERE a.estado = 'terminada'
            AND a.estadoProceso = 'Carga de evidencias'
            ORDER BY t.nombreTecnologo
        """

        cursor.execute(sql)
        resultado = cursor.fetchall()

        return resultado

    def verificarEvidenciasCompletas(self, id_autoevaluacion):

        sql = """
            SELECT COUNT(*)
            FROM asignacionusu AS a
            WHERE a.idAutoevaluacion_FK = %s
            AND NOT EXISTS (
                SELECT 1
                FROM evidencias AS e
                WHERE e.idAsignacionUSU_FK = a.idAsignacionUSU
                AND (
                    e.archivo1 IS NOT NULL
                    OR e.archivo2 IS NOT NULL
                    OR e.archivo3 IS NOT NULL
                    OR e.archivo4 IS NOT NULL
                    OR e.archivo5 IS NOT NULL
                )
            )
        """

        cursor.execute(sql, (id_autoevaluacion,))
        resultado = cursor.fetchone()

        return resultado[0] == 0
    
    
    def finalizarCargaEvidencias(self, id_autoevaluacion):

        # Verificar que estén asignados los 42 ítems
        progreso = self.progresoAutoevaluacion(id_autoevaluacion)

        total_items = progreso[0]
        items_asignados = progreso[1]

        if total_items != 42 or items_asignados != 42:
            raise ValueError(
                "No se puede cerrar la carga. Deben estar asignados los 42 ítems."
            )

        # Verificar que todos tengan al menos una evidencia
        if not self.verificarEvidenciasCompletas(id_autoevaluacion):
            raise ValueError(
                "No se puede cerrar la carga. Hay ítems sin evidencias."
            )

        sql = """
            UPDATE autoevaluaciones_regi
            SET estadoProceso = 'Calificación'
            WHERE idAutoevaluacion = %s
            AND estado = 'terminada'
            AND estadoProceso = 'Carga de evidencias'
        """

        cursor.execute(sql, (id_autoevaluacion,))

        if cursor.rowcount != 1:
            database.rollback()
            raise ValueError(
                "No se pudo cerrar la carga de evidencias."
            )

        database.commit()

        return True
    
    def calcularValoracionPorRol(self, id_asignacion):

        sql = """
            SELECT
                a.idRol1_FK,
                a.idRol2_FK,
                a.idRol3_FK,
                a.idRol4_FK,

                AVG(CASE
                    WHEN u.idRoles_FK = a.idRol1_FK
                    THEN vi.calificacion
                END) AS promedioRol1,

                AVG(CASE
                    WHEN u.idRoles_FK = a.idRol2_FK
                    THEN vi.calificacion
                END) AS promedioRol2,

                AVG(CASE
                    WHEN u.idRoles_FK = a.idRol3_FK
                    THEN vi.calificacion
                END) AS promedioRol3,

                AVG(CASE
                    WHEN u.idRoles_FK = a.idRol4_FK
                    THEN vi.calificacion
                END) AS promedioRol4

            FROM asignacionusu AS a

            LEFT JOIN valoracionindividual AS vi
                ON a.idAsignacionUSU = vi.idAsignacionUSU_FK

            LEFT JOIN usuarios AS u
                ON vi.idUsuario_FK = u.idUsuario

            WHERE a.idAsignacionUSU = %s

            GROUP BY
                a.idAsignacionUSU,
                a.idRol1_FK,
                a.idRol2_FK,
                a.idRol3_FK,
                a.idRol4_FK
        """

        cursor.execute(sql, (id_asignacion,))
        resultado = cursor.fetchone()

        return resultado
    
    def guardarValoracionConsolidada(self, id_asignacion):

        promedios = self.calcularValoracionPorRol(id_asignacion)

        if not promedios:
            return False

        rol1, rol2, rol3, rol4 = promedios[4:8]

        # Verificar que los cuatro roles tengan calificaciones
        if None in (rol1, rol2, rol3, rol4):
            return False

        ponderado_final = (rol1 + rol2 + rol3 + rol4) / 4

        sql = """
            INSERT INTO valoracion (
                idAsignacionUSU_FK,
                rol1VAL,
                porcentaje1,
                rol2VAL,
                porcentaje2,
                rol3VAL,
                porcentaje3,
                rol4VAL,
                porcentaje4,
                ponderadoFinal
            )
            VALUES (%s, %s, 25, %s, 25, %s, 25, %s, 25, %s)
            ON DUPLICATE KEY UPDATE
                rol1VAL = VALUES(rol1VAL),
                rol2VAL = VALUES(rol2VAL),
                rol3VAL = VALUES(rol3VAL),
                rol4VAL = VALUES(rol4VAL),
                ponderadoFinal = VALUES(ponderadoFinal)
        """

        valores = (
            id_asignacion,
            rol1,
            rol2,
            rol3,
            rol4,
            ponderado_final
        )

        cursor.execute(sql, valores)
        database.commit()

        return True
    
    def listarValoracionesPorCondicion(self, id_autoevaluacion):

        sql = """
            SELECT
                a.idAsignacionUSU,
                i.idItems,
                i.`descripción`,
                c.idCondicion,
                c.nombreCondicion,

                v.rol1VAL,
                v.rol2VAL,
                v.rol3VAL,
                v.rol4VAL,
                v.ponderadoFinal

            FROM asignacionusu AS a

            INNER JOIN items AS i
                ON a.idItemsAsignados_FK = i.idItems

            INNER JOIN condiciones AS c
                ON i.idCondicion_FK = c.idCondicion

            LEFT JOIN valoracion AS v
                ON a.idAsignacionUSU = v.idAsignacionUSU_FK

            WHERE a.idAutoevaluacion_FK = %s

            ORDER BY c.idCondicion, i.idItems
        """

        cursor.execute(sql, (id_autoevaluacion,))
        resultado = cursor.fetchall()

        return resultado