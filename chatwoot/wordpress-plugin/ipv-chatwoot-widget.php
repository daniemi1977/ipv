<?php
/**
 * Plugin Name: IPV Chatwoot Widget
 * Description: Mostra la chat Chatwoot sul sito. Configurazione in Impostazioni > Chatwoot.
 * Version: 1.0.0
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

add_action( 'admin_menu', function () {
	add_options_page( 'Chatwoot', 'Chatwoot', 'manage_options', 'ipv-chatwoot', 'ipv_chatwoot_settings_page' );
} );

add_action( 'admin_init', function () {
	register_setting( 'ipv_chatwoot', 'ipv_chatwoot_url', array( 'sanitize_callback' => 'esc_url_raw' ) );
	register_setting( 'ipv_chatwoot', 'ipv_chatwoot_token', array( 'sanitize_callback' => 'sanitize_text_field' ) );
} );

function ipv_chatwoot_settings_page() {
	?>
	<div class="wrap">
		<h1>Chatwoot</h1>
		<form method="post" action="options.php">
			<?php settings_fields( 'ipv_chatwoot' ); ?>
			<table class="form-table">
				<tr>
					<th><label for="ipv_chatwoot_url">URL Chatwoot</label></th>
					<td><input type="url" class="regular-text" id="ipv_chatwoot_url" name="ipv_chatwoot_url" placeholder="https://chat.tuodominio.it" value="<?php echo esc_attr( get_option( 'ipv_chatwoot_url' ) ); ?>"></td>
				</tr>
				<tr>
					<th><label for="ipv_chatwoot_token">Website Token</label></th>
					<td><input type="text" class="regular-text" id="ipv_chatwoot_token" name="ipv_chatwoot_token" value="<?php echo esc_attr( get_option( 'ipv_chatwoot_token' ) ); ?>">
					<p class="description">Chatwoot &gt; Impostazioni &gt; Inbox &gt; (inbox Sito web) &gt; Configurazione.</p></td>
				</tr>
			</table>
			<?php submit_button(); ?>
		</form>
	</div>
	<?php
}

add_action( 'wp_footer', function () {
	$url   = untrailingslashit( get_option( 'ipv_chatwoot_url' ) );
	$token = get_option( 'ipv_chatwoot_token' );
	if ( ! $url || ! $token ) {
		return;
	}
	$user = wp_get_current_user();
	?>
	<script>
	window.chatwootSettings = { locale: 'it', position: 'right' };
	(function (d, t) {
		var g = d.createElement(t), s = d.getElementsByTagName(t)[0];
		g.src = <?php echo wp_json_encode( $url . '/packs/js/sdk.js' ); ?>;
		g.defer = true; g.async = true;
		s.parentNode.insertBefore(g, s);
		g.onload = function () {
			window.chatwootSDK.run({ websiteToken: <?php echo wp_json_encode( $token ); ?>, baseUrl: <?php echo wp_json_encode( $url ); ?> });
		};
	})(document, 'script');
	<?php if ( $user->exists() ) : ?>
	window.addEventListener('chatwoot:ready', function () {
		window.$chatwoot.setUser(<?php echo wp_json_encode( 'wp-' . $user->ID ); ?>, {
			email: <?php echo wp_json_encode( $user->user_email ); ?>,
			name: <?php echo wp_json_encode( $user->display_name ); ?>
		});
	});
	<?php endif; ?>
	</script>
	<?php
} );
