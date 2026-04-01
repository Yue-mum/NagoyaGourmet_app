#全部のテンプレートで利用できる変数を定義するためのコンテキストプロセッサ

#サービス設定をテンプレートに渡すための関数
def service_settings(request):
    try:
        from admin_panel.models import ServiceSettings
        #ServiceSettingsモデルから最初のレコードを取得。存在しない場合はNoneを返す
        settings_obj = ServiceSettings.objects.first()
    except Exception:
        settings_obj = None
    return {'service_settings': settings_obj}
