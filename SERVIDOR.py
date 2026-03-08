#!/usr/bin/env python3
"""
Servidor Simple para DIA D App - VERSIÓN 2.1
Con fotos + agregar insumos + mostrar motivo de retiro
"""

import http.server
import socketserver
import os
from pathlib import Path

# Configuración
PORT = 8080
DIRECTORY = Path(__file__).parent

class MyHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(DIRECTORY), **kwargs)
    
    def end_headers(self):
        # Headers para PWA
        self.send_header('Service-Worker-Allowed', '/')
        self.send_header('Cache-Control', 'no-cache')
        super().end_headers()

def main():
    os.chdir(DIRECTORY)
    
    with socketserver.TCPServer(("", PORT), MyHTTPRequestHandler) as httpd:
        print("=" * 70)
        print(f"🚀 Servidor DIA D - VERSIÓN 2.1 iniciado!")
        print("=" * 70)
        print(f"\n📱 Abre esta URL en tu navegador:\n")
        print(f"   http://localhost:{PORT}")
        print(f"   http://127.0.0.1:{PORT}")
        print(f"\n📡 Desde tu tablet (misma red WiFi):")
        print(f"   http://TU-IP:{PORT}")
        print(f"\n⚠️  INSTALACIÓN EN TABLET:")
        print(f"   1. Conecta tablet a la misma WiFi que esta PC")
        print(f"   2. Android: Abre Chrome")
        print(f"      iOS/iPad: Abre Safari")
        print(f"   3. Escribe: http://IP-DE-ESTA-PC:{PORT}")
        print(f"   4. Android: Toca 'Instalar' cuando aparezca el banner")
        print(f"      iOS: Compartir ⬆️ → 'Añadir a pantalla de inicio'")
        print("\n✨ FUNCIONALIDADES v2.1:")
        print("   ✅ Sistema de alertas (≤8 días)")
        print("   ✅ Semáforo visual (rojo/amarillo/verde)")
        print("   ✅ Gestión de retiros con trazabilidad")
        print("   ✅ 📝 Muestra motivo del retiro (NUEVO)")
        print("   ✅ Historial completo de movimientos")
        print("   ✅ 📸 Fotos de insumos (clic en fila)")
        print("   ✅ ➕ Agregar insumos manualmente")
        print("   ✅ Exportación a Excel")
        print("   ✅ Funciona 100% offline")
        print("\n💡 MEJORA EN ESTA VERSIÓN:")
        print("   • Al retirar un insumo, ahora se muestra:")
        print("     - Nombre de quien retiró")
        print("     - Motivo del retiro")
        print("\n🛑 Para detener el servidor: Presiona Ctrl+C")
        print("=" * 70)
        
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n\n🛑 Servidor detenido")
            httpd.shutdown()

if __name__ == "__main__":
    main()
