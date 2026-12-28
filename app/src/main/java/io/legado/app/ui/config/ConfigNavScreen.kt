package io.legado.app.ui.config

import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.runtime.Composable
import androidx.compose.ui.Modifier
import androidx.compose.ui.input.nestedscroll.nestedScroll
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.unit.dp
import androidx.lifecycle.compose.dropUnlessResumed
import io.legado.app.R
import io.legado.app.ui.theme.adaptiveContentPadding
import io.legado.app.ui.widget.components.AppScaffold
import io.legado.app.ui.widget.components.icon.AppIcons
import io.legado.app.ui.widget.components.SplicedColumnGroup
import io.legado.app.ui.widget.components.settingItem.ClickableSettingItem
import io.legado.app.ui.widget.components.topbar.GlassMediumFlexibleTopAppBar
import io.legado.app.ui.widget.components.topbar.GlassTopAppBarDefaults
import io.legado.app.ui.widget.components.topbar.TopBarNavigationButton
import io.legado.app.ui.widget.components.topbar.TopBarActionButton

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun ConfigNavScreen(
    onBackClick: () -> Unit,
    onNavigateToOther: () -> Unit,
    onNavigateToRead: () -> Unit,
    onNavigateToManga: () -> Unit,
    onNavigateToReadAloud: () -> Unit,
    onNavigateToCover: () -> Unit,
    onNavigateToTheme: () -> Unit,
    onNavigateToBackup: () -> Unit,
    onNavigateToAi: () -> Unit,
    onNavigateToDownloadCache: () -> Unit,
    onNavigateToTranslation: () -> Unit,
    onNavigateToLab: () -> Unit,
    onNavigateToPrivate: () -> Unit,
    onNavigateToBubble: () -> Unit,
    onSearchSettings: () -> Unit,
) {
    val scrollBehavior = GlassTopAppBarDefaults.defaultScrollBehavior()

    // 拾阅：设置入口只留纯阅读所需的 8 项。
    // 朗读（多角色配音）、气泡（漫画翻译气泡）、AI、翻译、实验室都不再给入口；
    // 对应页面仍是可编译代码，留待后续批次物理删除。
    AppScaffold(
        modifier = Modifier.nestedScroll(scrollBehavior.nestedScrollConnection),
        topBar = {
            GlassMediumFlexibleTopAppBar(
                title = stringResource(R.string.setting),
                scrollBehavior = scrollBehavior,
                navigationIcon = {
                    TopBarNavigationButton(onClick = onBackClick)
                },
                actions = {
                    TopBarActionButton(
                        onClick = dropUnlessResumed(block = onSearchSettings),
                        imageVector = AppIcons.Search,
                        contentDescription = stringResource(R.string.settings_search_title),
                    )
                }
            )
        }
    ) { paddingValues ->
        LazyColumn(
            modifier = Modifier.fillMaxSize(),
            contentPadding = adaptiveContentPadding(
                top = paddingValues.calculateTopPadding(),
                bottom = 120.dp
            )
        ) {
            item {
                SplicedColumnGroup {
                    ClickableSettingItem(
                        title = stringResource(R.string.theme_setting),
                        onClick = onNavigateToTheme
                    )
                    ClickableSettingItem(
                        title = stringResource(R.string.other_setting),
                        onClick = onNavigateToOther
                    )
                    ClickableSettingItem(
                        title = stringResource(R.string.read_config),
                        onClick = onNavigateToRead
                    )
                    ClickableSettingItem(
                        title = stringResource(R.string.manga_config),
                        onClick = onNavigateToManga
                    )
                    ClickableSettingItem(
                        title = stringResource(R.string.cover_config),
                        onClick = onNavigateToCover
                    )
                    ClickableSettingItem(
                        title = stringResource(R.string.download_cache_config),
                        onClick = onNavigateToDownloadCache
                    )
                    ClickableSettingItem(
                        title = stringResource(R.string.backup_restore),
                        onClick = onNavigateToBackup
                    )
                    ClickableSettingItem(
                        title = stringResource(R.string.privacy),
                        onClick = onNavigateToPrivate
                    )
                }
            }
        }
    }
}
